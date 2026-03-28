"""
Script to help download FUnIE-GAN pre-trained weights
"""
import os
import requests
from tqdm import tqdm

def download_file(url, destination):
    """Download file with progress bar"""
    response = requests.get(url, stream=True)
    total_size = int(response.headers.get('content-length', 0))
    
    os.makedirs(os.path.dirname(destination), exist_ok=True)
    
    with open(destination, 'wb') as f, tqdm(
        desc=destination,
        total=total_size,
        unit='B',
        unit_scale=True,
        unit_divisor=1024,
    ) as pbar:
        for chunk in response.iter_content(chunk_size=8192):
            if chunk:
                f.write(chunk)
                pbar.update(len(chunk))
    
    print(f"✅ Downloaded to {destination}")


def main():
    print("=" * 60)
    print("FUNIE-GAN MODEL DOWNLOADER")
    print("=" * 60)
    
    # Model URLs (these are examples - update with actual URLs)
    models = {
        "1": {
            "name": "FUnIE-GAN Generator (EUVP trained)",
            "url": None,  # Add actual URL when available
            "file": "checkpoints/funie_generator_euvp.pth"
        },
        "2": {
            "name": "Custom trained model (from Kaggle)",
            "url": None,
            "file": "checkpoints/custom_model.pth"
        }
    }
    
    print("\nAvailable models:")
    for key, model in models.items():
        status = "✅ URL available" if model["url"] else "❌ No URL"
        print(f"{key}. {model['name']} - {status}")
    
    print("\n" + "=" * 60)
    print("MANUAL DOWNLOAD INSTRUCTIONS")
    print("=" * 60)
    print("\nSince pre-trained weights URLs may not be publicly available,")
    print("here's how to get the model manually:\n")
    
    print("Option 1: Download from GitHub Releases")
    print("  1. Visit: https://github.com/xahidbuffon/funie-gan/releases")
    print("  2. Download the .pth or .pkl model file")
    print("  3. Place it in: underwater-ai-backend/checkpoints/")
    print("  4. Rename to: funie_generator.pth\n")
    
    print("Option 2: Download from Google Drive (if shared by authors)")
    print("  1. Check the GitHub README for Google Drive links")
    print("  2. Download the model file")
    print("  3. Place it in: underwater-ai-backend/checkpoints/")
    print("  4. Rename to: funie_generator.pth\n")
    
    print("Option 3: Use Your Kaggle-Trained Model")
    print("  1. Download best_model.pth from your Kaggle notebook")
    print("  2. Place it in: underwater-ai-backend/checkpoints/")
    print("  3. Rename to: custom_model.pth\n")
    
    print("Option 4: Use Classical Enhancement (No Model Needed)")
    print("  1. Just run: python app.py")
    print("  2. System will use CLAHE + White Balance")
    print("  3. Works immediately, no download needed!\n")
    
    print("=" * 60)
    print("AFTER DOWNLOADING MODEL")
    print("=" * 60)
    print("\nTo use the model:")
    print("  Windows CMD:")
    print("    set MODEL_PATH=checkpoints/funie_generator.pth")
    print("    python app.py\n")
    print("  Windows PowerShell:")
    print("    $env:MODEL_PATH='checkpoints/funie_generator.pth'")
    print("    python app.py\n")
    
    print("To test the model:")
    print("    python test_enhancer.py\n")
    
    # Create checkpoints directory
    os.makedirs('checkpoints', exist_ok=True)
    print("✅ Created checkpoints/ directory")
    
    # Check if any models exist
    if os.path.exists('checkpoints'):
        models_found = [f for f in os.listdir('checkpoints') if f.endswith('.pth')]
        if models_found:
            print(f"\n✅ Found {len(models_found)} model(s) in checkpoints/:")
            for model in models_found:
                print(f"   - {model}")
        else:
            print("\nℹ️ No models found in checkpoints/ yet")
    
    print("\n" + "=" * 60)


if __name__ == "__main__":
    main()
