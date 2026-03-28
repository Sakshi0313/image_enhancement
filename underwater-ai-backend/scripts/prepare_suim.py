import os
import shutil
from pathlib import Path
import random

def organize_suim_dataset():
    """
    Organize SUIM dataset into train/val/test splits
    """
    print("=" * 60)
    print("ORGANIZING SUIM DATASET")
    print("=" * 60)
    
    # Get paths
    script_dir = Path(__file__).parent
    project_root = script_dir.parent
    
    source_base = project_root / "datasets" / "SUIM" / "train_val"
    output_base = project_root / "datasets" / "SUIM_organized"
    
    # Create output directories
    splits = ['train', 'val', 'test']
    for split in splits:
        os.makedirs(output_base / split / "images", exist_ok=True)
        os.makedirs(output_base / split / "masks", exist_ok=True)
    
    print(f"\nSource: {source_base}")
    print(f"Output: {output_base}\n")
    
    # Get all images
    images_dir = source_base / "images"
    masks_dir = source_base / "masks"
    
    if not images_dir.exists() or not masks_dir.exists():
        print("❌ Error: images or masks folder not found!")
        return
    
    # Get all image files
    image_files = sorted([f for f in os.listdir(images_dir) 
                         if f.lower().endswith(('.jpg', '.jpeg', '.png'))])
    
    print(f"Found {len(image_files)} images")
    
    # Shuffle for random split
    random.shuffle(image_files)
    
    # Split: 70% train, 15% val, 15% test
    total = len(image_files)
    train_size = int(total * 0.70)
    val_size = int(total * 0.15)
    
    train_files = image_files[:train_size]
    val_files = image_files[train_size:train_size + val_size]
    test_files = image_files[train_size + val_size:]
    
    print(f"\nSplit:")
    print(f"  Train: {len(train_files)} images")
    print(f"  Val: {len(val_files)} images")
    print(f"  Test: {len(test_files)} images")
    
    # Copy files
    def copy_files(file_list, split_name):
        count = 0
        for img_file in file_list:
            # Copy image
            src_img = images_dir / img_file
            dst_img = output_base / split_name / "images" / img_file
            shutil.copy2(src_img, dst_img)
            
            # Copy corresponding mask (same name but .bmp extension)
            mask_file = img_file.replace('.jpg', '.bmp').replace('.jpeg', '.bmp').replace('.png', '.bmp')
            src_mask = masks_dir / mask_file
            
            if src_mask.exists():
                dst_mask = output_base / split_name / "masks" / mask_file
                shutil.copy2(src_mask, dst_mask)
            else:
                print(f"  ⚠️  Warning: Mask not found for {img_file}")
            
            count += 1
            if count % 200 == 0:
                print(f"  Copied {count}/{len(file_list)} images...")
        
        return count
    
    print("\nCopying files...")
    train_count = copy_files(train_files, 'train')
    val_count = copy_files(val_files, 'val')
    test_count = copy_files(test_files, 'test')
    
    # Summary
    print("\n" + "=" * 60)
    print("ORGANIZATION COMPLETE!")
    print("=" * 60)
    print(f"Total Training Images: {train_count}")
    print(f"Total Validation Images: {val_count}")
    print(f"Total Test Images: {test_count}")
    print(f"Grand Total: {train_count + val_count + test_count}")
    print(f"\nOrganized dataset location: {output_base}")
    print("\n✅ Ready for training!")

if __name__ == "__main__":
    random.seed(42)  # For reproducibility
    organize_suim_dataset()
