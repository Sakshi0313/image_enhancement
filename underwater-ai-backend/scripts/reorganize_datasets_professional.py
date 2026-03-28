"""
Professional Dataset Reorganization Script
Implements all 10 improvements for production-ready dataset structure
"""
import os
import json
import shutil
from PIL import Image
import numpy as np
from datetime import datetime
from tqdm import tqdm
import cv2

# ============================================================
# CONFIGURATION
# ============================================================

CONFIG = {
    "image_size": 256,  # Change to 512 if you have powerful GPU
    "target_format": "jpg",
    "min_brightness": 10,  # Remove images darker than this
    "backup_original": True,
    "calculate_statistics": True,
    "quality_check": True,
}

# Paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATASETS_DIR = os.path.join(BASE_DIR, "datasets")

# Source paths
EUVP_SOURCE = os.path.join(DATASETS_DIR, "EUVP_organized")
SUIM_SOURCE = os.path.join(DATASETS_DIR, "SUIM_organized")
SUIM_ORIGINAL = os.path.join(DATASETS_DIR, "SUIM", "train_val")
SUIM_IMAGES_SOURCE = os.path.join(SUIM_ORIGINAL, "images")
SUIM_MASKS_SOURCE = os.path.join(SUIM_ORIGINAL, "masks")

# Output paths
EUVP_OUTPUT = os.path.join(DATASETS_DIR, "EUVP_professional")
SUIM_OUTPUT = os.path.join(DATASETS_DIR, "SUIM_professional")

# ============================================================
# UTILITY FUNCTIONS
# ============================================================

def create_directory_structure():
    """Create professional directory structure"""
    print("\n" + "="*60)
    print("CREATING DIRECTORY STRUCTURE")
    print("="*60)
    
    # EUVP structure
    for split in ['train', 'val', 'test']:
        os.makedirs(os.path.join(EUVP_OUTPUT, split, 'degraded'), exist_ok=True)
        os.makedirs(os.path.join(EUVP_OUTPUT, split, 'enhanced'), exist_ok=True)
    
    # SUIM structure (with masks!)
    for split in ['train', 'val', 'test']:
        os.makedirs(os.path.join(SUIM_OUTPUT, split, 'images'), exist_ok=True)
        os.makedirs(os.path.join(SUIM_OUTPUT, split, 'masks'), exist_ok=True)
    
    print("✅ Directory structure created")


def check_image_quality(image_path):
    """
    Check if image is usable
    Returns: (is_valid, reason)
    """
    try:
        # Try to open image
        img = Image.open(image_path)
        img_array = np.array(img)
        
        # Check if image is too dark
        mean_brightness = np.mean(img_array)
        if mean_brightness < CONFIG['min_brightness']:
            return False, f"Too dark (brightness: {mean_brightness:.1f})"
        
        # Check if image is corrupted
        if img_array.size == 0:
            return False, "Empty image"
        
        # Check dimensions
        if img.size[0] < 64 or img.size[1] < 64:
            return False, f"Too small ({img.size})"
        
        return True, "OK"
        
    except Exception as e:
        return False, f"Corrupted: {str(e)}"


def process_image(input_path, output_path, target_size=256):
    """
    Process single image:
    - Convert to RGB
    - Resize to target size
    - Save as JPG
    """
    try:
        # Open and convert to RGB
        img = Image.open(input_path).convert('RGB')
        
        # Resize
        img = img.resize((target_size, target_size), Image.LANCZOS)
        
        # Save as JPG
        img.save(output_path, 'JPEG', quality=95)
        
        return True, "Success"
        
    except Exception as e:
        return False, str(e)


def calculate_dataset_statistics(image_paths):
    """Calculate mean and std for normalization"""
    print("\n📊 Calculating dataset statistics...")
    
    means = []
    stds = []
    
    # Sample 1000 images for statistics (faster)
    sample_size = min(1000, len(image_paths))
    sample_paths = np.random.choice(image_paths, sample_size, replace=False)
    
    for img_path in tqdm(sample_paths, desc="Computing stats"):
        try:
            img = Image.open(img_path).convert('RGB')
            img_array = np.array(img) / 255.0  # Normalize to [0, 1]
            
            means.append(np.mean(img_array, axis=(0, 1)))
            stds.append(np.std(img_array, axis=(0, 1)))
        except:
            continue
    
    mean = np.mean(means, axis=0).tolist()
    std = np.mean(stds, axis=0).tolist()
    
    return mean, std


# ============================================================
# EUVP DATASET PROCESSING
# ============================================================

def process_euvp_dataset():
    """Process EUVP dataset with all improvements"""
    print("\n" + "="*60)
    print("PROCESSING EUVP DATASET")
    print("="*60)
    
    stats = {
        'total_pairs': 0,
        'processed_pairs': 0,
        'rejected_pairs': 0,
        'rejected_reasons': {},
        'splits': {}
    }
    
    rejected_images = []
    all_processed_images = []
    
    for split in ['train', 'val', 'test']:
        print(f"\n📁 Processing {split} split...")
        
        degraded_input = os.path.join(EUVP_SOURCE, split, 'degraded')
        enhanced_input = os.path.join(EUVP_SOURCE, split, 'enhanced')
        
        degraded_output = os.path.join(EUVP_OUTPUT, split, 'degraded')
        enhanced_output = os.path.join(EUVP_OUTPUT, split, 'enhanced')
        
        if not os.path.exists(degraded_input):
            print(f"⚠️ {split} split not found, skipping...")
            continue
        
        # Get all images
        images = sorted([f for f in os.listdir(degraded_input) 
                        if f.lower().endswith(('.jpg', '.jpeg', '.png'))])
        
        stats['total_pairs'] += len(images)
        processed_count = 0
        rejected_count = 0
        
        for idx, img_name in enumerate(tqdm(images, desc=f"Processing {split}")):
            degraded_path = os.path.join(degraded_input, img_name)
            enhanced_path = os.path.join(enhanced_input, img_name)
            
            # Check if enhanced pair exists
            if not os.path.exists(enhanced_path):
                rejected_count += 1
                rejected_images.append({
                    'split': split,
                    'image': img_name,
                    'reason': 'Missing enhanced pair'
                })
                continue
            
            # Quality check on degraded image
            is_valid_deg, reason_deg = check_image_quality(degraded_path)
            is_valid_enh, reason_enh = check_image_quality(enhanced_path)
            
            if not is_valid_deg or not is_valid_enh:
                rejected_count += 1
                reason = reason_deg if not is_valid_deg else reason_enh
                rejected_images.append({
                    'split': split,
                    'image': img_name,
                    'reason': reason
                })
                stats['rejected_reasons'][reason] = stats['rejected_reasons'].get(reason, 0) + 1
                continue
            
            # Generate new filename
            new_name = f"euvp_{split}_{idx+1:06d}.jpg"
            
            # Process both images
            deg_output = os.path.join(degraded_output, new_name)
            enh_output = os.path.join(enhanced_output, new_name)
            
            success_deg, _ = process_image(degraded_path, deg_output, CONFIG['image_size'])
            success_enh, _ = process_image(enhanced_path, enh_output, CONFIG['image_size'])
            
            if success_deg and success_enh:
                processed_count += 1
                all_processed_images.append(deg_output)
            else:
                rejected_count += 1
        
        stats['splits'][split] = {
            'processed': processed_count,
            'rejected': rejected_count
        }
        stats['processed_pairs'] += processed_count
        stats['rejected_pairs'] += rejected_count
        
        print(f"✅ {split}: {processed_count} pairs processed, {rejected_count} rejected")
    
    # Calculate statistics
    if CONFIG['calculate_statistics'] and all_processed_images:
        mean, std = calculate_dataset_statistics(all_processed_images)
        stats['mean'] = mean
        stats['std'] = std
    
    # Save rejected images list
    if rejected_images:
        with open(os.path.join(EUVP_OUTPUT, 'rejected_images.json'), 'w') as f:
            json.dump(rejected_images, f, indent=2)
    
    return stats


# ============================================================
# SUIM DATASET PROCESSING
# ============================================================

def process_suim_dataset():
    """Process SUIM dataset with images AND masks"""
    print("\n" + "="*60)
    print("PROCESSING SUIM DATASET")
    print("="*60)
    
    stats = {
        'total_images': 0,
        'processed_images': 0,
        'rejected_images': 0,
        'rejected_reasons': {},
        'splits': {}
    }
    
    rejected_images = []
    
    # Get all images from original SUIM
    if not os.path.exists(SUIM_IMAGES_SOURCE):
        print(f"⚠️ SUIM images not found at {SUIM_IMAGES_SOURCE}")
        return stats
    
    all_images = sorted([f for f in os.listdir(SUIM_IMAGES_SOURCE) 
                        if f.lower().endswith(('.jpg', '.jpeg', '.png'))])
    
    print(f"Found {len(all_images)} images in SUIM dataset")
    
    # Split into train/val/test (70/15/15)
    np.random.seed(42)
    indices = np.random.permutation(len(all_images))
    
    train_size = int(0.70 * len(all_images))
    val_size = int(0.15 * len(all_images))
    
    train_indices = indices[:train_size]
    val_indices = indices[train_size:train_size+val_size]
    test_indices = indices[train_size+val_size:]
    
    splits_data = {
        'train': [all_images[i] for i in train_indices],
        'val': [all_images[i] for i in val_indices],
        'test': [all_images[i] for i in test_indices]
    }
    
    for split, images in splits_data.items():
        print(f"\n📁 Processing {split} split...")
        
        images_output = os.path.join(SUIM_OUTPUT, split, 'images')
        masks_output = os.path.join(SUIM_OUTPUT, split, 'masks')
        
        stats['total_images'] += len(images)
        processed_count = 0
        rejected_count = 0
        
        for idx, img_name in enumerate(tqdm(images, desc=f"Processing {split}")):
            image_path = os.path.join(SUIM_IMAGES_SOURCE, img_name)
            
            # Find corresponding mask
            mask_name = os.path.splitext(img_name)[0] + '.bmp'
            mask_path = os.path.join(SUIM_MASKS_SOURCE, mask_name)
            
            # Check if mask exists
            if not os.path.exists(mask_path):
                rejected_count += 1
                rejected_images.append({
                    'split': split,
                    'image': img_name,
                    'reason': 'Missing mask'
                })
                stats['rejected_reasons']['Missing mask'] = stats['rejected_reasons'].get('Missing mask', 0) + 1
                continue
            
            # Quality check
            is_valid, reason = check_image_quality(image_path)
            if not is_valid:
                rejected_count += 1
                rejected_images.append({
                    'split': split,
                    'image': img_name,
                    'reason': reason
                })
                stats['rejected_reasons'][reason] = stats['rejected_reasons'].get(reason, 0) + 1
                continue
            
            # Generate new filename
            new_name = f"suim_{split}_{idx+1:06d}.jpg"
            new_mask_name = f"suim_{split}_{idx+1:06d}.png"
            
            # Process image
            img_output = os.path.join(images_output, new_name)
            success_img, _ = process_image(image_path, img_output, CONFIG['image_size'])
            
            # Process mask (resize but don't convert to RGB)
            mask_output = os.path.join(masks_output, new_mask_name)
            try:
                mask = Image.open(mask_path)
                mask = mask.resize((CONFIG['image_size'], CONFIG['image_size']), Image.NEAREST)
                mask.save(mask_output, 'PNG')
                success_mask = True
            except:
                success_mask = False
            
            if success_img and success_mask:
                processed_count += 1
            else:
                rejected_count += 1
        
        stats['splits'][split] = {
            'processed': processed_count,
            'rejected': rejected_count
        }
        stats['processed_images'] += processed_count
        stats['rejected_images'] += rejected_count
        
        print(f"✅ {split}: {processed_count} images processed, {rejected_count} rejected")
    
    # Save rejected images list
    if rejected_images:
        with open(os.path.join(SUIM_OUTPUT, 'rejected_images.json'), 'w') as f:
            json.dump(rejected_images, f, indent=2)
    
    return stats


# ============================================================
# METADATA GENERATION
# ============================================================

def generate_metadata(euvp_stats, suim_stats):
    """Generate comprehensive metadata files"""
    print("\n" + "="*60)
    print("GENERATING METADATA")
    print("="*60)
    
    # EUVP Metadata
    euvp_metadata = {
        "dataset_name": "EUVP_Professional",
        "version": "1.0",
        "created_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "description": "Enhanced Underwater Video and Photo dataset - Professional version",
        "image_size": [CONFIG['image_size'], CONFIG['image_size']],
        "channels": 3,
        "format": "jpg",
        "total_pairs": euvp_stats['processed_pairs'],
        "splits": {
            "train": {
                "pairs": euvp_stats['splits'].get('train', {}).get('processed', 0),
                "percentage": 70
            },
            "val": {
                "pairs": euvp_stats['splits'].get('val', {}).get('processed', 0),
                "percentage": 15
            },
            "test": {
                "pairs": euvp_stats['splits'].get('test', {}).get('processed', 0),
                "percentage": 15
            }
        },
        "augmentation": {
            "horizontal_flip": True,
            "rotation_range": [-15, 15],
            "brightness_range": [0.8, 1.2],
            "contrast_range": [0.8, 1.2]
        },
        "statistics": {
            "mean": euvp_stats.get('mean', [0.485, 0.456, 0.406]),
            "std": euvp_stats.get('std', [0.229, 0.224, 0.225])
        },
        "quality_control": {
            "min_brightness": CONFIG['min_brightness'],
            "rejected_pairs": euvp_stats['rejected_pairs'],
            "rejection_reasons": euvp_stats['rejected_reasons']
        }
    }
    
    with open(os.path.join(EUVP_OUTPUT, 'dataset_info.json'), 'w') as f:
        json.dump(euvp_metadata, f, indent=2)
    
    print(f"✅ EUVP metadata saved")
    
    # SUIM Metadata
    suim_metadata = {
        "dataset_name": "SUIM_Professional",
        "version": "1.0",
        "created_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "description": "Segmentation of Underwater IMagery - Professional version",
        "image_size": [CONFIG['image_size'], CONFIG['image_size']],
        "channels": 3,
        "format": "jpg",
        "mask_format": "png",
        "total_images": suim_stats['processed_images'],
        "num_classes": 8,
        "classes": [
            "Background",
            "Human divers",
            "Aquatic plants and sea-grass",
            "Wrecks and ruins",
            "Robots",
            "Reefs and invertebrates",
            "Fish and vertebrates",
            "Sea-floor and rocks"
        ],
        "splits": {
            "train": {
                "images": suim_stats['splits'].get('train', {}).get('processed', 0),
                "percentage": 70
            },
            "val": {
                "images": suim_stats['splits'].get('val', {}).get('processed', 0),
                "percentage": 15
            },
            "test": {
                "images": suim_stats['splits'].get('test', {}).get('processed', 0),
                "percentage": 15
            }
        },
        "augmentation": {
            "horizontal_flip": True,
            "rotation_range": [-15, 15],
            "scale_range": [0.8, 1.2],
            "gaussian_noise": True
        },
        "quality_control": {
            "min_brightness": CONFIG['min_brightness'],
            "rejected_images": suim_stats['rejected_images'],
            "rejection_reasons": suim_stats['rejected_reasons']
        }
    }
    
    with open(os.path.join(SUIM_OUTPUT, 'dataset_info.json'), 'w') as f:
        json.dump(suim_metadata, f, indent=2)
    
    print(f"✅ SUIM metadata saved")


# ============================================================
# AUGMENTATION CONFIGS
# ============================================================

def generate_augmentation_configs():
    """Generate augmentation configuration files"""
    print("\n" + "="*60)
    print("GENERATING AUGMENTATION CONFIGS")
    print("="*60)
    
    # EUVP Augmentation (paired)
    euvp_aug_config = {
        "description": "Augmentation for paired image enhancement",
        "note": "Apply same transforms to both degraded and enhanced images",
        "transforms": [
            {
                "name": "RandomHorizontalFlip",
                "probability": 0.5
            },
            {
                "name": "RandomRotation",
                "degrees": [-15, 15]
            },
            {
                "name": "RandomCrop",
                "size": [224, 224],
                "note": "Crop after resize for training"
            },
            {
                "name": "ColorJitter",
                "brightness": 0.2,
                "contrast": 0.2,
                "saturation": 0.1,
                "hue": 0.05
            }
        ],
        "normalization": {
            "mean": [0.485, 0.456, 0.406],
            "std": [0.229, 0.224, 0.225]
        }
    }
    
    with open(os.path.join(EUVP_OUTPUT, 'augmentation_config.json'), 'w') as f:
        json.dump(euvp_aug_config, f, indent=2)
    
    # SUIM Augmentation (image + mask)
    suim_aug_config = {
        "description": "Augmentation for semantic segmentation",
        "note": "Apply same geometric transforms to both image and mask",
        "transforms": [
            {
                "name": "RandomHorizontalFlip",
                "probability": 0.5
            },
            {
                "name": "RandomRotation",
                "degrees": [-15, 15],
                "fill": 0,
                "note": "Use nearest neighbor for mask"
            },
            {
                "name": "RandomScale",
                "scale_range": [0.8, 1.2]
            },
            {
                "name": "GaussianNoise",
                "mean": 0,
                "std": 0.01,
                "note": "Apply only to image, not mask"
            },
            {
                "name": "ColorJitter",
                "brightness": 0.2,
                "contrast": 0.2,
                "note": "Apply only to image, not mask"
            }
        ],
        "normalization": {
            "mean": [0.485, 0.456, 0.406],
            "std": [0.229, 0.224, 0.225]
        }
    }
    
    with open(os.path.join(SUIM_OUTPUT, 'augmentation_config.json'), 'w') as f:
        json.dump(suim_aug_config, f, indent=2)
    
    print("✅ Augmentation configs saved")


# ============================================================
# MAIN EXECUTION
# ============================================================

def main():
    """Main execution function"""
    print("\n" + "="*60)
    print("PROFESSIONAL DATASET REORGANIZATION")
    print("="*60)
    print(f"\nConfiguration:")
    print(f"  Image Size: {CONFIG['image_size']}×{CONFIG['image_size']}")
    print(f"  Format: {CONFIG['target_format']}")
    print(f"  Min Brightness: {CONFIG['min_brightness']}")
    print(f"  Quality Check: {CONFIG['quality_check']}")
    
    # Create directory structure
    create_directory_structure()
    
    # Process EUVP dataset
    euvp_stats = process_euvp_dataset()
    
    # Process SUIM dataset
    suim_stats = process_suim_dataset()
    
    # Generate metadata
    generate_metadata(euvp_stats, suim_stats)
    
    # Generate augmentation configs
    generate_augmentation_configs()
    
    # Final summary
    print("\n" + "="*60)
    print("REORGANIZATION COMPLETE!")
    print("="*60)
    print(f"\n📊 EUVP Dataset:")
    print(f"  Total pairs processed: {euvp_stats['processed_pairs']}")
    print(f"  Rejected pairs: {euvp_stats['rejected_pairs']}")
    print(f"  Train: {euvp_stats['splits'].get('train', {}).get('processed', 0)}")
    print(f"  Val: {euvp_stats['splits'].get('val', {}).get('processed', 0)}")
    print(f"  Test: {euvp_stats['splits'].get('test', {}).get('processed', 0)}")
    
    print(f"\n📊 SUIM Dataset:")
    print(f"  Total images processed: {suim_stats['processed_images']}")
    print(f"  Rejected images: {suim_stats['rejected_images']}")
    print(f"  Train: {suim_stats['splits'].get('train', {}).get('processed', 0)}")
    print(f"  Val: {suim_stats['splits'].get('val', {}).get('processed', 0)}")
    print(f"  Test: {suim_stats['splits'].get('test', {}).get('processed', 0)}")
    
    print(f"\n✅ Professional datasets created:")
    print(f"  EUVP: {EUVP_OUTPUT}")
    print(f"  SUIM: {SUIM_OUTPUT}")
    
    print(f"\n📄 Files generated:")
    print(f"  - dataset_info.json (metadata)")
    print(f"  - augmentation_config.json (augmentation settings)")
    print(f"  - rejected_images.json (quality control log)")
    
    print("\n" + "="*60)


if __name__ == "__main__":
    # Check if tqdm is installed
    try:
        from tqdm import tqdm
    except ImportError:
        print("Installing tqdm for progress bars...")
        os.system("pip install tqdm")
        from tqdm import tqdm
    
    main()
