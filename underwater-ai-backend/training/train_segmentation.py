"""
Training script for DeepLabV3+ (Marine Object Segmentation)
"""
import os
import sys
import argparse
import json
from datetime import datetime
import torch
import torch.nn as nn
from torch.utils.data import DataLoader
from torch.utils.tensorboard import SummaryWriter
from tqdm import tqdm

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from models.deeplabv3plus import DeepLabV3Plus
from training.dataset_loaders import SUIMDataset, get_suim_transforms
from training.losses import HybridSegmentationLoss
from training.metrics import calculate_iou, calculate_pixel_accuracy, calculate_dice_score


class EarlyStopping:
    """Early stopping to stop training when validation loss doesn't improve"""
    def __init__(self, patience=10, min_delta=0.001):
        self.patience = patience
        self.min_delta = min_delta
        self.counter = 0
        self.best_loss = None
        self.early_stop = False
    
    def __call__(self, val_loss):
        if self.best_loss is None:
            self.best_loss = val_loss
        elif val_loss > self.best_loss - self.min_delta:
            self.counter += 1
            if self.counter >= self.patience:
                self.early_stop = True
        else:
            self.best_loss = val_loss
            self.counter = 0


def train_epoch(model, train_loader, criterion, optimizer, device, epoch):
    """Train for one epoch"""
    model.train()
    total_loss = 0
    total_dice = 0
    total_ce = 0
    
    pbar = tqdm(train_loader, desc=f'Epoch {epoch} [Train]')
    for batch_idx, (images, masks) in enumerate(pbar):
        images = images.to(device)
        masks = masks.to(device)
        
        # Forward pass
        pred = model(images)
        loss, metrics = criterion(pred, masks)
        
        # Backward pass
        optimizer.zero_grad()
        loss.backward()
        optimizer.step()
        
        # Accumulate metrics
        total_loss += metrics['total']
        total_dice += metrics['dice']
        total_ce += metrics['ce']
        
        # Update progress bar
        pbar.set_postfix({
            'loss': f"{metrics['total']:.4f}",
            'dice': f"{metrics['dice']:.4f}",
            'ce': f"{metrics['ce']:.4f}"
        })
    
    # Average metrics
    avg_loss = total_loss / len(train_loader)
    avg_dice = total_dice / len(train_loader)
    avg_ce = total_ce / len(train_loader)
    
    return avg_loss, avg_dice, avg_ce


def validate(model, val_loader, criterion, device, epoch, num_classes=8):
    """Validate the model"""
    model.eval()
    total_loss = 0
    total_dice = 0
    total_ce = 0
    total_iou = 0
    total_pixel_acc = 0
    total_dice_score = 0
    
    pbar = tqdm(val_loader, desc=f'Epoch {epoch} [Val]')
    with torch.no_grad():
        for images, masks in pbar:
            images = images.to(device)
            masks = masks.to(device)
            
            # Forward pass
            pred = model(images)
            loss, metrics = criterion(pred, masks)
            
            # Calculate additional metrics
            mean_iou, _ = calculate_iou(pred, masks, num_classes)
            pixel_acc = calculate_pixel_accuracy(pred, masks)
            mean_dice, _ = calculate_dice_score(pred, masks, num_classes)
            
            # Accumulate metrics
            total_loss += metrics['total']
            total_dice += metrics['dice']
            total_ce += metrics['ce']
            total_iou += mean_iou
            total_pixel_acc += pixel_acc
            total_dice_score += mean_dice
            
            # Update progress bar
            pbar.set_postfix({
                'loss': f"{metrics['total']:.4f}",
                'iou': f"{mean_iou:.4f}",
                'acc': f"{pixel_acc:.4f}"
            })
    
    # Average metrics
    avg_loss = total_loss / len(val_loader)
    avg_dice = total_dice / len(val_loader)
    avg_ce = total_ce / len(val_loader)
    avg_iou = total_iou / len(val_loader)
    avg_pixel_acc = total_pixel_acc / len(val_loader)
    avg_dice_score = total_dice_score / len(val_loader)
    
    return avg_loss, avg_dice, avg_ce, avg_iou, avg_pixel_acc, avg_dice_score


def save_checkpoint(model, optimizer, epoch, loss, iou, pixel_acc, checkpoint_dir, is_best=False):
    """Save model checkpoint"""
    os.makedirs(checkpoint_dir, exist_ok=True)
    
    checkpoint = {
        'epoch': epoch,
        'model_state_dict': model.state_dict(),
        'optimizer_state_dict': optimizer.state_dict(),
        'loss': loss,
        'iou': iou,
        'pixel_acc': pixel_acc,
        'timestamp': datetime.now().isoformat()
    }
    
    # Save regular checkpoint
    if epoch % 5 == 0:  # Save every 5 epochs
        path = os.path.join(checkpoint_dir, f'checkpoint_epoch_{epoch}.pth')
        torch.save(checkpoint, path)
        print(f"Saved checkpoint: {path}")
    
    # Save best checkpoint
    if is_best:
        path = os.path.join(checkpoint_dir, 'deeplabv3plus_best.pth')
        torch.save(checkpoint, path)
        print(f"✅ Saved best model: {path} (mIoU: {iou:.4f}, Acc: {pixel_acc:.4f})")


def main(args):
    # Setup
    device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
    print(f"Using device: {device}")
    
    # Create directories
    os.makedirs(args.checkpoint_dir, exist_ok=True)
    os.makedirs(args.log_dir, exist_ok=True)
    
    # Initialize model
    model = DeepLabV3Plus(num_classes=8, pretrained=True).to(device)
    print(f"Model parameters: {sum(p.numel() for p in model.parameters()):,}")
    
    # Class weights for handling imbalance
    class_weights = [0.5, 2.0, 1.5, 2.5, 3.0, 1.5, 1.0, 1.0]
    
    # Loss and optimizer
    criterion = HybridSegmentationLoss(
        dice_weight=0.5,
        ce_weight=0.5,
        class_weights=class_weights
    )
    optimizer = torch.optim.Adam(model.parameters(), lr=args.lr)
    scheduler = torch.optim.lr_scheduler.CosineAnnealingLR(
        optimizer, T_max=args.epochs, eta_min=1e-6
    )
    
    # Datasets
    train_dataset = SUIMDataset(
        root_dir=args.data_dir,
        split='train',
        transform=get_suim_transforms('train'),
        augment=True
    )
    val_dataset = SUIMDataset(
        root_dir=args.data_dir,
        split='val',
        transform=get_suim_transforms('val'),
        augment=False
    )
    
    train_loader = DataLoader(
        train_dataset,
        batch_size=args.batch_size,
        shuffle=True,
        num_workers=args.num_workers,
        pin_memory=True
    )
    val_loader = DataLoader(
        val_dataset,
        batch_size=args.batch_size,
        shuffle=False,
        num_workers=args.num_workers,
        pin_memory=True
    )
    
    print(f"Train samples: {len(train_dataset)}")
    print(f"Val samples: {len(val_dataset)}")
    print(f"Batch size: {args.batch_size}")
    print(f"Steps per epoch: {len(train_loader)}")
    print(f"Classes: {train_dataset.num_classes}")
    
    # TensorBoard
    writer = SummaryWriter(args.log_dir)
    
    # Early stopping
    early_stopping = EarlyStopping(patience=args.patience)
    
    # Training loop
    best_iou = 0
    print("\n" + "="*60)
    print("STARTING TRAINING")
    print("="*60)
    
    for epoch in range(1, args.epochs + 1):
        print(f"\nEpoch {epoch}/{args.epochs}")
        print("-" * 60)
        
        # Train
        train_loss, train_dice, train_ce = train_epoch(
            model, train_loader, criterion, optimizer, device, epoch
        )
        
        # Validate
        val_loss, val_dice, val_ce, val_iou, val_pixel_acc, val_dice_score = validate(
            model, val_loader, criterion, device, epoch, num_classes=8
        )
        
        # Learning rate scheduling
        scheduler.step()
        
        # Log to TensorBoard
        writer.add_scalar('Loss/train', train_loss, epoch)
        writer.add_scalar('Loss/val', val_loss, epoch)
        writer.add_scalar('Metrics/mIoU', val_iou, epoch)
        writer.add_scalar('Metrics/PixelAccuracy', val_pixel_acc, epoch)
        writer.add_scalar('Metrics/DiceScore', val_dice_score, epoch)
        writer.add_scalar('Learning_Rate', optimizer.param_groups[0]['lr'], epoch)
        
        # Print summary
        print(f"\nEpoch {epoch} Summary:")
        print(f"  Train Loss: {train_loss:.4f} | Val Loss: {val_loss:.4f}")
        print(f"  Val mIoU: {val_iou:.4f} | Val Pixel Acc: {val_pixel_acc:.4f}")
        print(f"  Val Dice: {val_dice_score:.4f}")
        print(f"  LR: {optimizer.param_groups[0]['lr']:.6f}")
        
        # Save checkpoint
        is_best = val_iou > best_iou
        if is_best:
            best_iou = val_iou
        
        save_checkpoint(
            model, optimizer, epoch, val_loss, val_iou, val_pixel_acc,
            args.checkpoint_dir, is_best=is_best
        )
        
        # Early stopping
        early_stopping(val_loss)
        if early_stopping.early_stop:
            print(f"\n⚠️  Early stopping triggered at epoch {epoch}")
            break
    
    print("\n" + "="*60)
    print("TRAINING COMPLETE!")
    print(f"Best mIoU: {best_iou:.4f}")
    print("="*60)
    
    writer.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Train DeepLabV3+ for marine object segmentation')
    parser.add_argument('--data-dir', type=str, default='datasets/SUIM_professional',
                        help='Path to SUIM dataset')
    parser.add_argument('--checkpoint-dir', type=str, default='checkpoints/segmentation',
                        help='Directory to save checkpoints')
    parser.add_argument('--log-dir', type=str, default='logs/segmentation',
                        help='Directory for TensorBoard logs')
    parser.add_argument('--epochs', type=int, default=100,
                        help='Number of epochs')
    parser.add_argument('--batch-size', type=int, default=8,
                        help='Batch size')
    parser.add_argument('--lr', type=float, default=0.001,
                        help='Learning rate')
    parser.add_argument('--num-workers', type=int, default=4,
                        help='Number of data loading workers')
    parser.add_argument('--patience', type=int, default=10,
                        help='Early stopping patience')
    
    args = parser.parse_args()
    main(args)
