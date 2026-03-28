"""
PyTorch Dataset loaders for EUVP and SUIM datasets
"""
import os
import json
import numpy as np
import torch
from torch.utils.data import Dataset
from PIL import Image
import torchvision.transforms as transforms
import torchvision.transforms.functional as TF
import random


class EUVPDataset(Dataset):
    """
    EUVP Dataset for underwater image enhancement
    Returns paired degraded and enhanced images
    """
    def __init__(self, root_dir, split='train', transform=None, augment=False):
        self.root_dir = root_dir
        self.split = split
        self.transform = transform
        self.augment = augment
        
        # Paths
        self.degraded_dir = os.path.join(root_dir, split, 'degraded')
        self.enhanced_dir = os.path.join(root_dir, split, 'enhanced')
        
        # Get image list
        self.images = sorted(os.listdir(self.degraded_dir))
        
        # Load dataset info
        info_path = os.path.join(root_dir, 'dataset_info.json')
        with open(info_path, 'r') as f:
            self.info = json.load(f)
        
        print(f"Loaded EUVP {split} set: {len(self.images)} pairs")
    
    def __len__(self):
        return len(self.images)
    
    def __getitem__(self, idx):
        img_name = self.images[idx]
        
        # Load images
        degraded_path = os.path.join(self.degraded_dir, img_name)
        enhanced_path = os.path.join(self.enhanced_dir, img_name)
        
        degraded = Image.open(degraded_path).convert('RGB')
        enhanced = Image.open(enhanced_path).convert('RGB')
        
        # Apply synchronized augmentation
        if self.augment:
            degraded, enhanced = self._apply_augmentation(degraded, enhanced)
        
        # Apply transforms
        if self.transform:
            degraded = self.transform(degraded)
            enhanced = self.transform(enhanced)
        
        return degraded, enhanced
    
    def _apply_augmentation(self, degraded, enhanced):
        """Apply synchronized augmentation to both images"""
        # Random horizontal flip
        if random.random() > 0.5:
            degraded = TF.hflip(degraded)
            enhanced = TF.hflip(enhanced)
        
        # Random rotation
        if random.random() > 0.5:
            angle = random.uniform(-15, 15)
            degraded = TF.rotate(degraded, angle)
            enhanced = TF.rotate(enhanced, angle)
        
        return degraded, enhanced


class SUIMDataset(Dataset):
    """
    SUIM Dataset for marine object segmentation
    Returns images and corresponding segmentation masks
    """

    def __init__(self, root_dir, split='train', transform=None, augment=False):
        self.root_dir = root_dir
        self.split = split
        self.transform = transform
        self.augment = augment
        
        # Paths
        self.images_dir = os.path.join(root_dir, split, 'images')
        self.masks_dir = os.path.join(root_dir, split, 'masks')
        
        # Get image list
        self.images = sorted(os.listdir(self.images_dir))
        
        # Load dataset info
        info_path = os.path.join(root_dir, 'dataset_info.json')
        with open(info_path, 'r') as f:
            self.info = json.load(f)
        
        self.num_classes = self.info['num_classes']
        self.class_names = self.info['classes']
        
        print(f"Loaded SUIM {split} set: {len(self.images)} images")
    
    def __len__(self):
        return len(self.images)
    
    def __getitem__(self, idx):
        img_name = self.images[idx]
        mask_name = img_name.replace('.jpg', '.png')
        
        # Load image and mask
        image_path = os.path.join(self.images_dir, img_name)
        mask_path = os.path.join(self.masks_dir, mask_name)
        
        image = Image.open(image_path).convert('RGB')
        mask = Image.open(mask_path)
        
        # Apply synchronized augmentation
        if self.augment:
            image, mask = self._apply_augmentation(image, mask)
        
        # Apply transforms to image
        if self.transform:
            image = self.transform(image)
        
        # Convert mask to tensor (class indices)
        mask = np.array(mask)
        if len(mask.shape) == 3:  # If mask is RGB, take first channel
            mask = mask[:, :, 0]
        mask = torch.from_numpy(mask).long()
        
        return image, mask
    
    def _apply_augmentation(self, image, mask):
        """Apply synchronized augmentation to image and mask"""
        # Random horizontal flip
        if random.random() > 0.5:
            image = TF.hflip(image)
            mask = TF.hflip(mask)
        
        # Random rotation
        if random.random() > 0.5:
            angle = random.uniform(-15, 15)
            image = TF.rotate(image, angle)
            mask = TF.rotate(mask, angle, fill=0)
        
        return image, mask


def get_euvp_transforms(split='train'):
    """Get transforms for EUVP dataset"""
    # Load normalization stats
    info_path = 'datasets/EUVP_professional/dataset_info.json'
    with open(info_path, 'r') as f:
        info = json.load(f)
    
    mean = info['statistics']['mean']
    std = info['statistics']['std']
    
    transform = transforms.Compose([
        transforms.ToTensor(),
        transforms.Normalize(mean=mean, std=std)
    ])
    
    return transform


def get_suim_transforms(split='train'):
    """Get transforms for SUIM dataset (same normalization as EUVP)"""
    # Use same normalization as EUVP for consistency
    info_path = 'datasets/EUVP_professional/dataset_info.json'
    with open(info_path, 'r') as f:
        info = json.load(f)
    
    mean = info['statistics']['mean']
    std = info['statistics']['std']
    
    transform = transforms.Compose([
        transforms.ToTensor(),
        transforms.Normalize(mean=mean, std=std)
    ])
    
    return transform


def test_datasets():
    """Test dataset loaders"""
    import numpy as np
    
    print("Testing EUVP Dataset...")
    euvp_dataset = EUVPDataset(
        root_dir='datasets/EUVP_professional',
        split='train',
        transform=get_euvp_transforms('train'),
        augment=True
    )
    
    degraded, enhanced = euvp_dataset[0]
    print(f"  Degraded shape: {degraded.shape}")
    print(f"  Enhanced shape: {enhanced.shape}")
    print(f"  Dataset size: {len(euvp_dataset)}")
    assert degraded.shape == enhanced.shape == (3, 256, 256)
    print("  ✅ EUVP dataset test passed!")
    
    print("\nTesting SUIM Dataset...")
    suim_dataset = SUIMDataset(
        root_dir='datasets/SUIM_professional',
        split='train',
        transform=get_suim_transforms('train'),
        augment=True
    )
    
    image, mask = suim_dataset[0]
    print(f"  Image shape: {image.shape}")
    print(f"  Mask shape: {mask.shape}")
    print(f"  Unique classes: {torch.unique(mask).tolist()}")
    print(f"  Dataset size: {len(suim_dataset)}")
    assert image.shape == (3, 256, 256)
    assert mask.shape == (256, 256)
    print("  ✅ SUIM dataset test passed!")


if __name__ == "__main__":
    import numpy as np
    test_datasets()
