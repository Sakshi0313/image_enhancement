"""
Test script for Phase 1 implementation
Tests all model architectures, losses, metrics, and dataset loaders
"""
import sys
import torch

print("=" * 60)
print("PHASE 1 IMPLEMENTATION TEST")
print("=" * 60)

# Test 1: Attention U-Net
print("\n1. Testing Attention U-Net Architecture...")
try:
    from models.attention_unet import AttentionUNet
    model = AttentionUNet(in_channels=3, out_channels=3)
    x = torch.randn(2, 3, 256, 256)
    y = model(x)
    assert y.shape == (2, 3, 256, 256), "Output shape mismatch"
    assert y.min() >= 0 and y.max() <= 1, "Output range invalid"
    print("   ✅ Attention U-Net: PASSED")
except Exception as e:
    print(f"   ❌ Attention U-Net: FAILED - {e}")
    sys.exit(1)

# Test 2: DeepLabV3+
print("\n2. Testing DeepLabV3+ Architecture...")
try:
    from models.deeplabv3plus import DeepLabV3Plus
    model = DeepLabV3Plus(num_classes=8, pretrained=False)
    x = torch.randn(2, 3, 256, 256)
    y = model(x)
    assert y.shape == (2, 8, 256, 256), "Output shape mismatch"
    pred_classes = torch.argmax(y, dim=1)
    assert pred_classes.min() >= 0 and pred_classes.max() < 8, "Class range invalid"
    print("   ✅ DeepLabV3+: PASSED")
except Exception as e:
    print(f"   ❌ DeepLabV3+: FAILED - {e}")
    sys.exit(1)

# Test 3: Loss Functions
print("\n3. Testing Loss Functions...")
try:
    from training.losses import HybridEnhancementLoss, HybridSegmentationLoss
    
    # Enhancement loss
    enh_loss = HybridEnhancementLoss()
    pred = torch.rand(2, 3, 256, 256)
    target = torch.rand(2, 3, 256, 256)
    loss, metrics = enh_loss(pred, target)
    assert loss.item() >= 0, "Loss must be non-negative"
    
    # Segmentation loss
    seg_loss = HybridSegmentationLoss()
    pred = torch.randn(2, 8, 256, 256)
    target = torch.randint(0, 8, (2, 256, 256))
    loss, metrics = seg_loss(pred, target)
    assert loss.item() >= 0, "Loss must be non-negative"
    
    print("   ✅ Loss Functions: PASSED")
except Exception as e:
    print(f"   ❌ Loss Functions: FAILED - {e}")
    sys.exit(1)

# Test 4: Metrics
print("\n4. Testing Evaluation Metrics...")
try:
    from training.metrics import (
        calculate_psnr, calculate_ssim, calculate_uiqm,
        calculate_iou, calculate_pixel_accuracy, calculate_dice_score
    )
    
    # Enhancement metrics
    pred = torch.rand(2, 3, 256, 256)
    target = torch.rand(2, 3, 256, 256)
    psnr = calculate_psnr(pred, target)
    ssim = calculate_ssim(pred, target)
    uiqm = calculate_uiqm(pred[0])
    assert psnr > 0, "PSNR must be positive"
    assert 0 <= ssim <= 1, "SSIM must be in [0, 1]"
    
    # Segmentation metrics
    pred = torch.randn(2, 8, 256, 256)
    target = torch.randint(0, 8, (2, 256, 256))
    mean_iou, _ = calculate_iou(pred, target)
    pixel_acc = calculate_pixel_accuracy(pred, target)
    mean_dice, _ = calculate_dice_score(pred, target)
    assert 0 <= mean_iou <= 1, "IoU must be in [0, 1]"
    assert 0 <= pixel_acc <= 1, "Pixel accuracy must be in [0, 1]"
    
    print("   ✅ Evaluation Metrics: PASSED")
except Exception as e:
    print(f"   ❌ Evaluation Metrics: FAILED - {e}")
    sys.exit(1)

# Test 5: Dataset Loaders
print("\n5. Testing Dataset Loaders...")
try:
    from training.dataset_loaders import EUVPDataset, SUIMDataset, get_euvp_transforms, get_suim_transforms
    
    # EUVP Dataset
    euvp_dataset = EUVPDataset(
        root_dir='datasets/EUVP_professional',
        split='train',
        transform=get_euvp_transforms('train'),
        augment=False
    )
    degraded, enhanced = euvp_dataset[0]
    assert degraded.shape == enhanced.shape == (3, 256, 256), "EUVP shape mismatch"
    
    # SUIM Dataset
    suim_dataset = SUIMDataset(
        root_dir='datasets/SUIM_professional',
        split='train',
        transform=get_suim_transforms('train'),
        augment=False
    )
    image, mask = suim_dataset[0]
    assert image.shape == (3, 256, 256), "SUIM image shape mismatch"
    assert mask.shape == (256, 256), "SUIM mask shape mismatch"
    
    print("   ✅ Dataset Loaders: PASSED")
except Exception as e:
    print(f"   ❌ Dataset Loaders: FAILED - {e}")
    sys.exit(1)

# Summary
print("\n" + "=" * 60)
print("✅ ALL PHASE 1 TESTS PASSED!")
print("=" * 60)
print("\nPhase 1 Complete! You can now:")
print("1. Start training the Attention U-Net model")
print("2. Start training the DeepLabV3+ model")
print("\nNext: Run training scripts in Phase 2")
print("=" * 60)
