import sys, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, '.')

import torch
import numpy as np
from PIL import Image
import torchvision.transforms as transforms
import torch.nn as nn

MEAN = [0.2323, 0.4693, 0.4569]
STD  = [0.1562, 0.2097, 0.1985]
DEVICE = 'cpu'

# Build model
class ConvBlock(nn.Module):
    def __init__(self, in_ch, out_ch):
        super().__init__()
        self.conv = nn.Sequential(
            nn.Conv2d(in_ch, out_ch, 3, padding=1), nn.BatchNorm2d(out_ch), nn.ReLU(inplace=True),
            nn.Conv2d(out_ch, out_ch, 3, padding=1), nn.BatchNorm2d(out_ch), nn.ReLU(inplace=True)
        )
    def forward(self, x): return self.conv(x)

class AttentionGate(nn.Module):
    def __init__(self, F_g, F_l, F_int):
        super().__init__()
        self.W_g = nn.Sequential(nn.Conv2d(F_g, F_int, 1, bias=True), nn.BatchNorm2d(F_int))
        self.W_x = nn.Sequential(nn.Conv2d(F_l, F_int, 1, bias=True), nn.BatchNorm2d(F_int))
        self.psi = nn.Sequential(nn.Conv2d(F_int, 1, 1, bias=True), nn.BatchNorm2d(1), nn.Sigmoid())
        self.relu = nn.ReLU(inplace=True)
    def forward(self, g, x):
        return x * self.psi(self.relu(self.W_g(g) + self.W_x(x)))

class EncoderBlock(nn.Module):
    def __init__(self, in_ch, out_ch):
        super().__init__()
        self.conv = ConvBlock(in_ch, out_ch)
        self.pool = nn.MaxPool2d(2, 2)
    def forward(self, x):
        skip = self.conv(x)
        return self.pool(skip), skip

class DecoderBlock(nn.Module):
    def __init__(self, in_ch, out_ch):
        super().__init__()
        self.up = nn.ConvTranspose2d(in_ch, out_ch, 2, stride=2)
        self.attention = AttentionGate(out_ch, out_ch, out_ch // 2)
        self.conv = ConvBlock(out_ch * 2, out_ch)
    def forward(self, x, skip):
        x = self.up(x)
        return self.conv(torch.cat([x, self.attention(g=x, x=skip)], dim=1))

class AttentionUNet(nn.Module):
    def __init__(self):
        super().__init__()
        self.enc1 = EncoderBlock(3, 64)
        self.enc2 = EncoderBlock(64, 128)
        self.enc3 = EncoderBlock(128, 256)
        self.enc4 = EncoderBlock(256, 512)
        self.bottleneck = ConvBlock(512, 1024)
        self.dec4 = DecoderBlock(1024, 512)
        self.dec3 = DecoderBlock(512, 256)
        self.dec2 = DecoderBlock(256, 128)
        self.dec1 = DecoderBlock(128, 64)
        self.out = nn.Conv2d(64, 3, 1)
        self.sigmoid = nn.Sigmoid()
    def forward(self, x):
        x, s1 = self.enc1(x)
        x, s2 = self.enc2(x)
        x, s3 = self.enc3(x)
        x, s4 = self.enc4(x)
        x = self.bottleneck(x)
        x = self.dec4(x, s4)
        x = self.dec3(x, s3)
        x = self.dec2(x, s2)
        x = self.dec1(x, s1)
        return self.sigmoid(self.out(x))

model = AttentionUNet()
ckpt = torch.load('checkpoints/attention_unet_best.pth', map_location='cpu', weights_only=False)
model.load_state_dict(ckpt['model_state_dict'])
model.eval()
print(f"Model loaded - Epoch {ckpt['epoch']}, SSIM {ckpt['ssim']*100:.1f}%")

# Test with a sample image from dataset
test_img_path = 'datasets/EUVP_organized/test/degraded'
if os.path.exists(test_img_path):
    imgs = os.listdir(test_img_path)
    if imgs:
        img_path = os.path.join(test_img_path, imgs[0])
        img = Image.open(img_path).convert('RGB')
        
        transform = transforms.Compose([
            transforms.Resize((256, 256)),
            transforms.ToTensor(),
            transforms.Normalize(mean=MEAN, std=STD)
        ])
        
        inp = transform(img).unsqueeze(0)
        with torch.no_grad():
            out = model(inp)
        
        out_np = out.squeeze(0).numpy().transpose(1, 2, 0)
        print(f"Output range: [{out_np.min():.3f}, {out_np.max():.3f}]")
        print(f"Output mean per channel: R={out_np[:,:,0].mean():.3f}, G={out_np[:,:,1].mean():.3f}, B={out_np[:,:,2].mean():.3f}")
        
        # Save test output
        out_img = Image.fromarray((np.clip(out_np, 0, 1) * 255).astype(np.uint8))
        out_img.save('results/test_enhanced.jpg')
        print(f"✅ Saved test output to results/test_enhanced.jpg")
else:
    print("No test images found, using random input")
    inp = torch.randn(1, 3, 256, 256)
    with torch.no_grad():
        out = model(inp)
    out_np = out.squeeze(0).numpy().transpose(1, 2, 0)
    print(f"Output range: [{out_np.min():.3f}, {out_np.max():.3f}]")
