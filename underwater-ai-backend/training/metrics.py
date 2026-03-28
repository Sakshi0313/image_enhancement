"""
Evaluation metrics for underwater image enhancement and segmentation
"""
import torch
import numpy as np
from skimage.metrics import peak_signal_noise_ratio as psnr
from skimage.metrics import structural_similarity as ssim
import cv2


def calculate_psnr(pred, target):
    """
    Calculate PSNR (Peak Signal-to-Noise Ratio)
    Higher is better, typical range: 20-40 dB
    """
    # Convert to numpy and ensure range [0, 1]
    pred_np = pred.detach().cpu().numpy()
    target_np = target.detach().cpu().numpy()
    
    # Calculate PSNR for each image in batch
    psnr_values = []
    for i in range(pred_np.shape[0]):
        # Transpose from (C, H, W) to (H, W, C)
        pred_img = np.transpose(pred_np[i], (1, 2, 0))
        target_img = np.transpose(target_np[i], (1, 2, 0))
        
        psnr_val = psnr(target_img, pred_img, data_range=1.0)
        psnr_values.append(psnr_val)
    
    return np.mean(psnr_values)


def calculate_ssim(pred, target):
    """
    Calculate SSIM (Structural Similarity Index)
    Range: [0, 1], higher is better
    """
    pred_np = pred.detach().cpu().numpy()
    target_np = target.detach().cpu().numpy()
    
    ssim_values = []
    for i in range(pred_np.shape[0]):
        pred_img = np.transpose(pred_np[i], (1, 2, 0))
        target_img = np.transpose(target_np[i], (1, 2, 0))
        
        ssim_val = ssim(target_img, pred_img, data_range=1.0, channel_axis=2)
        ssim_values.append(ssim_val)
    
    return np.mean(ssim_values)


def calculate_uiqm(image):
    """
    Calculate UIQM (Underwater Image Quality Measure)
    Combines colorfulness, sharpness, and contrast
    Higher is better, typical range: 2-4
    """
    # Convert to numpy
    if torch.is_tensor(image):
        image = image.detach().cpu().numpy()
        image = np.transpose(image, (1, 2, 0))  # (H, W, C)
    
    # Ensure range [0, 255]
    if image.max() <= 1.0:
        image = (image * 255).astype(np.uint8)
    
    # Convert to LAB color space
    lab = cv2.cvtColor(image, cv2.COLOR_RGB2LAB)
    l, a, b = cv2.split(lab)
    
    # Colorfulness (UICM)
    rg = image[:, :, 0].astype(float) - image[:, :, 1].astype(float)
    yb = (image[:, :, 0].astype(float) + image[:, :, 1].astype(float)) / 2 - image[:, :, 2].astype(float)
    
    rg_std = np.std(rg)
    yb_std = np.std(yb)
    rg_mean = np.mean(rg)
    yb_mean = np.mean(yb)
    
    uicm = -0.0268 * np.sqrt(rg_std**2 + yb_std**2) + 0.1586 * np.sqrt(rg_mean**2 + yb_mean**2)
    
    # Sharpness (UISM)
    sobel_x = cv2.Sobel(l, cv2.CV_64F, 1, 0, ksize=3)
    sobel_y = cv2.Sobel(l, cv2.CV_64F, 0, 1, ksize=3)
    edges = np.sqrt(sobel_x**2 + sobel_y**2)
    uism = np.mean(edges)
    
    # Contrast (UIConM)
    uiconm = np.std(l) / 128.0
    
    # Combine metrics
    uiqm = 0.0282 * uicm + 0.2953 * uism + 3.5753 * uiconm
    
    return uiqm


def calculate_iou(pred, target, num_classes=8):
    """
    Calculate IoU (Intersection over Union) per class
    pred: (B, C, H, W) logits or (B, H, W) class indices
    target: (B, H, W) class indices
    """
    if pred.dim() == 4:  # Logits
        pred = torch.argmax(pred, dim=1)  # (B, H, W)
    
    iou_per_class = []
    
    for cls in range(num_classes):
        pred_mask = (pred == cls)
        target_mask = (target == cls)
        
        intersection = (pred_mask & target_mask).sum().float()
        union = (pred_mask | target_mask).sum().float()
        
        if union == 0:
            iou = float('nan')  # Class not present
        else:
            iou = (intersection / union).item()
        
        iou_per_class.append(iou)
    
    # Mean IoU (ignoring NaN values)
    valid_ious = [iou for iou in iou_per_class if not np.isnan(iou)]
    mean_iou = np.mean(valid_ious) if valid_ious else 0.0
    
    return mean_iou, iou_per_class


def calculate_pixel_accuracy(pred, target):
    """
    Calculate pixel accuracy
    pred: (B, C, H, W) logits or (B, H, W) class indices
    target: (B, H, W) class indices
    """
    if pred.dim() == 4:  # Logits
        pred = torch.argmax(pred, dim=1)
    
    correct = (pred == target).sum().float()
    total = target.numel()
    
    accuracy = (correct / total).item()
    
    return accuracy


def calculate_dice_score(pred, target, num_classes=8):
    """
    Calculate Dice score per class
    pred: (B, C, H, W) logits or (B, H, W) class indices
    target: (B, H, W) class indices
    """
    if pred.dim() == 4:  # Logits
        pred = torch.argmax(pred, dim=1)
    
    dice_per_class = []
    
    for cls in range(num_classes):
        pred_mask = (pred == cls)
        target_mask = (target == cls)
        
        intersection = (pred_mask & target_mask).sum().float()
        pred_sum = pred_mask.sum().float()
        target_sum = target_mask.sum().float()
        
        if pred_sum + target_sum == 0:
            dice = float('nan')
        else:
            dice = (2 * intersection / (pred_sum + target_sum)).item()
        
        dice_per_class.append(dice)
    
    # Mean Dice (ignoring NaN values)
    valid_dice = [d for d in dice_per_class if not np.isnan(d)]
    mean_dice = np.mean(valid_dice) if valid_dice else 0.0
    
    return mean_dice, dice_per_class


def test_metrics():
    """Test metric calculations"""
    print("Testing Enhancement Metrics...")
    pred = torch.rand(2, 3, 256, 256)
    target = torch.rand(2, 3, 256, 256)
    
    psnr_val = calculate_psnr(pred, target)
    ssim_val = calculate_ssim(pred, target)
    uiqm_val = calculate_uiqm(pred[0])
    
    print(f"  PSNR: {psnr_val:.2f} dB")
    print(f"  SSIM: {ssim_val:.4f}")
    print(f"  UIQM: {uiqm_val:.4f}")
    assert psnr_val > 0, "PSNR must be positive"
    assert 0 <= ssim_val <= 1, "SSIM must be in [0, 1]"
    print("  ✅ Enhancement metrics test passed!")
    
    print("\nTesting Segmentation Metrics...")
    pred = torch.randn(2, 8, 256, 256)
    target = torch.randint(0, 8, (2, 256, 256))
    
    mean_iou, iou_per_class = calculate_iou(pred, target, num_classes=8)
    pixel_acc = calculate_pixel_accuracy(pred, target)
    mean_dice, dice_per_class = calculate_dice_score(pred, target, num_classes=8)
    
    print(f"  Mean IoU: {mean_iou:.4f}")
    print(f"  Pixel Accuracy: {pixel_acc:.4f}")
    print(f"  Mean Dice: {mean_dice:.4f}")
    assert 0 <= mean_iou <= 1, "IoU must be in [0, 1]"
    assert 0 <= pixel_acc <= 1, "Pixel accuracy must be in [0, 1]"
    print("  ✅ Segmentation metrics test passed!")


if __name__ == "__main__":
    test_metrics()
