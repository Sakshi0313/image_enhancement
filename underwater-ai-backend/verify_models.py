import sys, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, '.')

import torch
import segmentation_models_pytorch as smp

print("✅ All packages OK")

ckpt1 = torch.load('checkpoints/attention_unet_best.pth', map_location='cpu', weights_only=False)
ckpt2 = torch.load('checkpoints/deeplabv3plus_best_main.pth', map_location='cpu', weights_only=False)

print(f"✅ Enhancement model - Epoch: {ckpt1['epoch']}, SSIM: {ckpt1['ssim']*100:.1f}%")
print(f"✅ Segmentation model - Epoch: {ckpt2['epoch']}, IoU: {ckpt2['iou']*100:.1f}%, Acc: {ckpt2['accuracy']*100:.1f}%")
print("✅ Both models ready for backend!")
