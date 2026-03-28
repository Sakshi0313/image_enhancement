import os
from pathlib import Path

script_dir = Path(__file__).parent
project_root = script_dir.parent
euvp_dir = project_root / "datasets" / "EUVP"

print("Checking EUVP directory structure:\n")
print(f"Base path: {euvp_dir}\n")

if not euvp_dir.exists():
    print(f"❌ EUVP directory not found!")
    exit()

print("Contents of EUVP folder:")
for item in os.listdir(euvp_dir):
    item_path = euvp_dir / item
    if os.path.isdir(item_path):
        print(f"\n📁 {item}/")
        
        # Check if this might be the Paired folder
        if item.lower() == 'paired':
            print(f"  ✅ Found Paired folder (actual name: '{item}')")
            print(f"  Contents:")
            for subitem in os.listdir(item_path):
                subitem_path = item_path / subitem
                if os.path.isdir(subitem_path):
                    print(f"    📁 {subitem}/")
                    # Check for trainA and trainB
                    for subsubitem in os.listdir(subitem_path):
                        subsubitem_path = subitem_path / subsubitem
                        if os.path.isdir(subsubitem_path):
                            file_count = len([f for f in os.listdir(subsubitem_path) if os.path.isfile(subsubitem_path / f)])
                            print(f"      📁 {subsubitem}/ ({file_count} files)")
    else:
        print(f"📄 {item}")
