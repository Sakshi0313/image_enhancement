"""
Custom loss functions for underwater image enhancement and segmentation
"""
import torch
import torch.nn as nn
import torch.nn.functional as F
from pytorch_msssim import ssim


class SSIMLoss(nn.Module):
    """SSIM (Structural Similarity Index) Loss"""
    def __init__(self):
        super(SSIMLoss, self).__init__()
    
    def forward(self, pred, target):
        # SSIM returns value in [0, 1], where 1 is perfect similarity
        # We want loss, so return 1 - SSIM
        return 1 - ssim(pred, target, data_range=1.0, size_average=True)


class HybridEnhancementLoss(nn.Module):
    """
    Hybrid loss for image enhancement: L1 + SSIM
    Combines pixel-wise accuracy (L1) with perceptual quality (SSIM)
    """
    def __init__(self, l1_weight=0.5, ssim_weight=0.5):
        super(HybridEnhancementLoss, self).__init__()
        self.l1_weight = l1_weight
        self.ssim_weight = ssim_weight
        self.l1_loss = nn.L1Loss()
        self.ssim_loss = SSIMLoss()
    
    def forward(self, pred, target):
        l1 = self.l1_loss(pred, target)
        ssim = self.ssim_loss(pred, target)
        
        total_loss = self.l1_weight * l1 + self.ssim_weight * ssim
        
        return total_loss, {'l1': l1.item(), 'ssim': ssim.item(), 'total': total_loss.item()}


class DiceLoss(nn.Module):
    """
    Dice Loss for segmentation
    Handles class imbalance better than CrossEntropy alone
    """
    def __init__(self, smooth=1.0):
        super(DiceLoss, self).__init__()
        self.smooth = smooth
    
    def forward(self, pred, target):
        # pred: (B, C, H, W) logits
        # target: (B, H, W) class indices
        
        pred = F.softmax(pred, dim=1)
        
        # Convert target to one-hot
        target_one_hot = F.one_hot(target, num_classes=pred.shape[1])  # (B, H, W, C)
        target_one_hot = target_one_hot.permute(0, 3, 1, 2).float()  # (B, C, H, W)
        
        # Flatten
        pred = pred.view(pred.shape[0], pred.shape[1], -1)  # (B, C, H*W)
        target_one_hot = target_one_hot.view(target_one_hot.shape[0], target_one_hot.shape[1], -1)
        
        # Dice coefficient
        intersection = (pred * target_one_hot).sum(dim=2)  # (B, C)
        union = pred.sum(dim=2) + target_one_hot.sum(dim=2)  # (B, C)
        
        dice = (2.0 * intersection + self.smooth) / (union + self.smooth)
        dice_loss = 1 - dice.mean()
        
        return dice_loss


class HybridSegmentationLoss(nn.Module):
    """
    Hybrid loss for segmentation: Dice + CrossEntropy
    Combines region-based (Dice) with pixel-wise (CE) optimization
    """
    def __init__(self, dice_weight=0.5, ce_weight=0.5, class_weights=None):
        super(HybridSegmentationLoss, self).__init__()
        self.dice_weight = dice_weight
        self.ce_weight = ce_weight
        self.dice_loss = DiceLoss()
        
        if class_weights is not None:
            class_weights = torch.tensor(class_weights, dtype=torch.float32)
        self.ce_loss = nn.CrossEntropyLoss(weight=class_weights)
    
    def forward(self, pred, target):
        dice = self.dice_loss(pred, target)
        ce = self.ce_loss(pred, target)
        
        total_loss = self.dice_weight * dice + self.ce_weight * ce
        
        return total_loss, {'dice': dice.item(), 'ce': ce.item(), 'total': total_loss.item()}


def test_losses():
    """Test loss functions"""
    print("Testing Enhancement Loss...")
    enhancement_loss = HybridEnhancementLoss()
    pred = torch.rand(2, 3, 256, 256)
    target = torch.rand(2, 3, 256, 256)
    loss, metrics = enhancement_loss(pred, target)
    print(f"  Loss: {loss.item():.4f}")
    print(f"  Metrics: {metrics}")
    assert loss.item() >= 0, "Loss must be non-negative"
    print("  ✅ Enhancement loss test passed!")
    
    print("\nTesting Segmentation Loss...")
    segmentation_loss = HybridSegmentationLoss(class_weights=[0.5, 2.0, 1.5, 2.5, 3.0, 1.5, 1.0, 1.0])
    pred = torch.randn(2, 8, 256, 256)
    target = torch.randint(0, 8, (2, 256, 256))
    loss, metrics = segmentation_loss(pred, target)
    print(f"  Loss: {loss.item():.4f}")
    print(f"  Metrics: {metrics}")
    assert loss.item() >= 0, "Loss must be non-negative"
    print("  ✅ Segmentation loss test passed!")


if __name__ == "__main__":
    test_losses()
