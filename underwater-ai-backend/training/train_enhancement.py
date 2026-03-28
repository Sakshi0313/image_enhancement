"""
Training script for Attention U-Net (Underwater Image Enhancement)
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

from models.attention_unet import AttentionUNet
from training.dataset_loaders import EUVPDataset, get_euvp_transforms
from training.losses import HybridEnhancementLoss
from training.metrics import calculate_psnr, calculate_ssim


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
    total_l1 = 0
    total_ssim = 0
    
    pbar = tqdm(train_loader, desc=f'Epoch {epoch} [Train]')
    for batch_idx, (degraded, enhanced) in enumerate(pbar):
        degraded = degraded.to(device)
        enhanced = enhanced.to(device)
        
        # Forward pass
        pred = model(degraded)
        loss, metrics = criterion(pred, enhanced)
        
        # Backward pass
        optimizer.zero_grad()
        loss.backward()
        optimizer.step()
        
        # Accumulate metrics
        total_loss += metrics['total']
        total_l1 += metrics['l1']
        total_ssim += metrics['ssim']
        
        # Update progress bar
        pbar.set_postfix({
            'loss': f"{metrics['total']:.4f}",
            'l1': f"{metrics['l1']:.4f}",
            'ssim': f"{metrics['ssim']:.4f}"
        })
    
    # Average metrics
    avg_loss = total_loss / len(train_loader)
    avg_l1 = total_l1 / len(train_loader)
    avg_ssim = total_ssim / len(train_loader)
    
    return avg_loss, avg_l1, avg_ssim


def validate(model, val_loader, criterion, device, epoch):
    """Validate the model"""
    model.eval()
    total_loss = 0
    total_l1 = 0
    total_ssim = 0
    total_psnr = 0
    total_ssim_metric = 0
    
    pbar = tqdm(val_loader, desc=f'Epoch {epoch} [Val]')
    with torch.no_grad():
        for degraded, enhanced in pbar:
            degraded = degraded.to(device)
            enhanced = enhanced.to(device)
            
            # Forward pass
            pred = model(degraded)
            loss, metrics = criterion(pred, enhanced)
            
            # Calculate additional metrics
            psnr = calculate_psnr(pred, enhanced)
            ssim_metric = calculate_ssim(pred, enhanced)
            
            # Accumulate metrics
            total_loss += metrics['total']
            total_l1 += metrics['l1']
            total_ssim += metrics['ssim']
            total_psnr += psnr
            total_ssim_metric += ssim_metric
            
            # Update progress bar
            pbar.set_postfix({
                'loss': f"{metrics['total']:.4f}",
                'psnr': f"{psnr:.2f}",
                'ssim': f"{ssim_metric:.4f}"
            })
    
    # Average metrics
    avg_loss = total_loss / len(val_loader)
    avg_l1 = total_l1 / len(val_loader)
    avg_ssim = total_ssim / len(val_loader)
    avg_psnr = total_psnr / len(val_loader)
    avg_ssim_metric = total_ssim_metric / len(val_loader)
    
    return avg_loss, avg_l1, avg_ssim, avg_psnr, avg_ssim_metric


def save_checkpoint(model, optimizer, epoch, loss, psnr, ssim, checkpoint_dir, is_best=False):
    """Save model checkpoint"""
    os.makedirs(checkpoint_dir, exist_ok=True)
    
    checkpoint = {
        'epoch': epoch,
        'model_state_dict': model.state_dict(),
        'optimizer_state_dict': optimizer.state_dict(),
        'loss': loss,
        'psnr': psnr,
        'ssim': ssim,
        'timestamp': datetime.now().isoformat()
    }
    
    # Save regular checkpoint
    if epoch % 5 == 0:  # Save every 5 epochs
        path = os.path.join(checkpoint_dir, f'checkpoint_epoch_{epoch}.pth')
        torch.save(checkpoint, path)
        print(f"Saved checkpoint: {path}")
    
    # Save best checkpoint
    if is_best:
        path = os.path.join(checkpoint_dir, 'attention_unet_best.pth')
        torch.save(checkpoint, path)
        print(f"✅ Saved best model: {path} (PSNR: {psnr:.2f}, SSIM: {ssim:.4f})")


def main(args):
    # Setup
    device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
    print(f"Using device: {device}")
    
    # Create directories
    os.makedirs(args.checkpoint_dir, exist_ok=True)
    os.makedirs(args.log_dir, exist_ok=True)
    
    # Initialize model
    model = AttentionUNet(in_channels=3, out_channels=3).to(device)
    print(f"Model parameters: {sum(p.numel() for p in model.parameters()):,}")
    
    # Loss and optimizer
    criterion = HybridEnhancementLoss(l1_weight=0.5, ssim_weight=0.5)
    optimizer = torch.optim.Adam(model.parameters(), lr=args.lr)
    scheduler = torch.optim.lr_scheduler.ReduceLROnPlateau(
        optimizer, mode='min', factor=0.5, patience=5
    )
    
    # Datasets
    train_dataset = EUVPDataset(
        root_dir=args.data_dir,
        split='train',
        transform=get_euvp_transforms('train'),
        augment=True
    )
    val_dataset = EUVPDataset(
        root_dir=args.data_dir,
        split='val',
        transform=get_euvp_transforms('val'),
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
    
    # TensorBoard
    writer = SummaryWriter(args.log_dir)
    
    # Early stopping
    early_stopping = EarlyStopping(patience=args.patience)
    
    # Training loop
    best_psnr = 0
    print("\n" + "="*60)
    print("STARTING TRAINING")
    print("="*60)
    
    for epoch in range(1, args.epochs + 1):
        print(f"\nEpoch {epoch}/{args.epochs}")
        print("-" * 60)
        
        # Train
        train_loss, train_l1, train_ssim = train_epoch(
            model, train_loader, criterion, optimizer, device, epoch
        )
        
        # Validate
        val_loss, val_l1, val_ssim, val_psnr, val_ssim_metric = validate(
            model, val_loader, criterion, device, epoch
        )
        
        # Learning rate scheduling
        scheduler.step(val_loss)
        
        # Log to TensorBoard
        writer.add_scalar('Loss/train', train_loss, epoch)
        writer.add_scalar('Loss/val', val_loss, epoch)
        writer.add_scalar('Metrics/PSNR', val_psnr, epoch)
        writer.add_scalar('Metrics/SSIM', val_ssim_metric, epoch)
        writer.add_scalar('Learning_Rate', optimizer.param_groups[0]['lr'], epoch)
        
        # Print summary
        print(f"\nEpoch {epoch} Summary:")
        print(f"  Train Loss: {train_loss:.4f} | Val Loss: {val_loss:.4f}")
        print(f"  Val PSNR: {val_psnr:.2f} dB | Val SSIM: {val_ssim_metric:.4f}")
        print(f"  LR: {optimizer.param_groups[0]['lr']:.6f}")
        
        # Save checkpoint
        is_best = val_psnr > best_psnr
        if is_best:
            best_psnr = val_psnr
        
        save_checkpoint(
            model, optimizer, epoch, val_loss, val_psnr, val_ssim_metric,
            args.checkpoint_dir, is_best=is_best
        )
        
        # Early stopping
        early_stopping(val_loss)
        if early_stopping.early_stop:
            print(f"\n⚠️  Early stopping triggered at epoch {epoch}")
            break
    
    print("\n" + "="*60)
    print("TRAINING COMPLETE!")
    print(f"Best PSNR: {best_psnr:.2f} dB")
    print("="*60)
    
    writer.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Train Attention U-Net for underwater image enhancement')
    parser.add_argument('--data-dir', type=str, default='datasets/EUVP_professional',
                        help='Path to EUVP dataset')
    parser.add_argument('--checkpoint-dir', type=str, default='checkpoints/enhancement',
                        help='Directory to save checkpoints')
    parser.add_argument('--log-dir', type=str, default='logs/enhancement',
                        help='Directory for TensorBoard logs')
    parser.add_argument('--epochs', type=int, default=100,
                        help='Number of epochs')
    parser.add_argument('--batch-size', type=int, default=16,
                        help='Batch size')
    parser.add_argument('--lr', type=float, default=0.0001,
                        help='Learning rate')
    parser.add_argument('--num-workers', type=int, default=4,
                        help='Number of data loading workers')
    parser.add_argument('--patience', type=int, default=10,
                        help='Early stopping patience')
    
    args = parser.parse_args()
    main(args)
