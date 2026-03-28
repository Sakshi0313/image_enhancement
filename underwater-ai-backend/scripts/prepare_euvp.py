import os
import shutil
from pathlib import Path
import random

def organize_euvp_dataset():
    """
    Organize EUVP dataset into train/val/test splits
    Uses the existing Paired data from underwater_imagenet, underwater_dark, and underwater_scenes
    """
    print("=" * 60)
    print("ORGANIZING EUVP DATASET")
    print("=" * 60)
    
    # Get paths
    script_dir = Path(__file__).parent
    project_root = script_dir.parent
    
    source_base = project_root / "datasets" / "EUVP" / "EUVP" / "Paired"
    output_base = project_root / "datasets" / "EUVP_organized"
    
    # Create output directories
    splits = ['train', 'val', 'test']
    for split in splits:
        os.makedirs(output_base / split / "degraded", exist_ok=True)
        os.makedirs(output_base / split / "enhanced", exist_ok=True)
    
    print(f"\nSource: {source_base}")
    print(f"Output: {output_base}\n")
    
    # Process each dataset type
    datasets = [
        'underwater_imagenet',  # 3700 pairs
        'underwater_dark',      # 5550 pairs
        'underwater_scenes'     # 2185 pairs
    ]
    
    total_train = 0
    total_val = 0
    total_test = 0
    
    for dataset_name in datasets:
        print(f"\nProcessing {dataset_name}...")
        
        degraded_dir = source_base / dataset_name / "trainA"
        enhanced_dir = source_base / dataset_name / "trainB"
        
        print(f"  Looking for: {degraded_dir}")
        print(f"  Looking for: {enhanced_dir}")
        
        if not degraded_dir.exists():
            print(f"  ❌ trainA not found at: {degraded_dir}")
            continue
            
        if not enhanced_dir.exists():
            print(f"  ❌ trainB not found at: {enhanced_dir}")
            continue
        
        # Get all image files
        degraded_images = sorted([f for f in os.listdir(degraded_dir) 
                                 if f.lower().endswith(('.jpg', '.jpeg', '.png'))])
        enhanced_images = sorted([f for f in os.listdir(enhanced_dir) 
                                 if f.lower().endswith(('.jpg', '.jpeg', '.png'))])
        
        # Ensure we have matching pairs
        common_images = set(degraded_images) & set(enhanced_images)
        image_list = sorted(list(common_images))
        
        print(f"  Found {len(image_list)} image pairs")
        
        # Shuffle for random split
        random.shuffle(image_list)
        
        # Split: 70% train, 15% val, 15% test
        total = len(image_list)
        train_size = int(total * 0.70)
        val_size = int(total * 0.15)
        
        train_images = image_list[:train_size]
        val_images = image_list[train_size:train_size + val_size]
        test_images = image_list[train_size + val_size:]
        
        print(f"  Split: {len(train_images)} train, {len(val_images)} val, {len(test_images)} test")
        
        # Copy files
        def copy_images(image_list, split_name):
            count = 0
            for img_name in image_list:
                # Copy degraded image
                src_deg = degraded_dir / img_name
                dst_deg = output_base / split_name / "degraded" / f"{dataset_name}_{img_name}"
                shutil.copy2(src_deg, dst_deg)
                
                # Copy enhanced image
                src_enh = enhanced_dir / img_name
                dst_enh = output_base / split_name / "enhanced" / f"{dataset_name}_{img_name}"
                shutil.copy2(src_enh, dst_enh)
                
                count += 1
                if count % 500 == 0:
                    print(f"    Copied {count}/{len(image_list)} images...")
            return count
        
        train_count = copy_images(train_images, 'train')
        val_count = copy_images(val_images, 'val')
        test_count = copy_images(test_images, 'test')
        
        total_train += train_count
        total_val += val_count
        total_test += test_count
    
    # Summary
    print("\n" + "=" * 60)
    print("ORGANIZATION COMPLETE!")
    print("=" * 60)
    print(f"Total Training Images: {total_train} pairs")
    print(f"Total Validation Images: {total_val} pairs")
    print(f"Total Test Images: {total_test} pairs")
    print(f"Grand Total: {total_train + total_val + total_test} pairs")
    print(f"\nOrganized dataset location: {output_base}")
    print("\n✅ Ready for training!")

if __name__ == "__main__":
    random.seed(42)  # For reproducibility
    organize_euvp_dataset()
