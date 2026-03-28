import os
from pathlib import Path

def check_structure():
    print("Checking dataset structure...\n")
    
    # Get the script's directory and go up one level to project root
    script_dir = Path(__file__).parent
    project_root = script_dir.parent
    
    print(f"Project root: {project_root}")
    print(f"Looking for datasets in: {project_root / 'datasets'}\n")
    
    # Check EUVP
    print("=" * 60)
    print("EUVP DATASET")
    print("=" * 60)
    
    euvp_base = project_root / "datasets" / "EUVP"
    
    if euvp_base.exists():
        print(f"✅ EUVP folder found at: {euvp_base}")
        print("\nFolder structure:")
        
        # List all subdirectories
        for root, dirs, files in os.walk(euvp_base):
            level = root.replace(str(euvp_base), '').count(os.sep)
            indent = '  ' * level
            folder_name = os.path.basename(root)
            print(f'{indent}📁 {folder_name}/')
            
            # Show file count
            if files:
                subindent = '  ' * (level + 1)
                # Show first few file extensions
                extensions = set([os.path.splitext(f)[1] for f in files[:10]])
                ext_str = ', '.join(extensions) if extensions else 'various'
                print(f'{subindent}📄 {len(files)} files ({ext_str})')
    else:
        print(f"❌ EUVP folder not found at: {euvp_base}")
        print(f"\n💡 Please create the folder or move your EUVP dataset to this location")
    
    # Check SUIM
    print("\n" + "=" * 60)
    print("SUIM DATASET")
    print("=" * 60)
    
    suim_base = project_root / "datasets" / "SUIM"
    
    if suim_base.exists():
        print(f"✅ SUIM folder found at: {suim_base}")
        print("\nFolder structure:")
        
        # List all subdirectories
        for root, dirs, files in os.walk(suim_base):
            level = root.replace(str(suim_base), '').count(os.sep)
            indent = '  ' * level
            folder_name = os.path.basename(root)
            print(f'{indent}📁 {folder_name}/')
            
            # Show file count
            if files:
                subindent = '  ' * (level + 1)
                # Show first few file extensions
                extensions = set([os.path.splitext(f)[1] for f in files[:10]])
                ext_str = ', '.join(extensions) if extensions else 'various'
                print(f'{subindent}📄 {len(files)} files ({ext_str})')
    else:
        print(f"❌ SUIM folder not found at: {suim_base}")
        print(f"\n💡 Please create the folder or move your SUIM dataset to this location")
    
    # Summary
    print("\n" + "=" * 60)
    print("SUMMARY")
    print("=" * 60)
    
    if euvp_base.exists() and suim_base.exists():
        print("✅ Both datasets found!")
        print("\n📋 Next steps:")
        print("1. Verify the folder structure matches expected format")
        print("2. Run preprocessing scripts to organize data")
        print("3. Start training!")
    else:
        print("⚠️  Datasets not found in expected location")
        print("\n📋 What to do:")
        print(f"1. Create folder: {project_root / 'datasets'}")
        print(f"2. Move/extract EUVP dataset to: {euvp_base}")
        print(f"3. Move/extract SUIM dataset to: {suim_base}")
        print("4. Run this script again to verify")

if __name__ == "__main__":
    check_structure()
