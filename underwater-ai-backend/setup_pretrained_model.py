"""
Setup script to copy pre-trained FUnIE-GAN model and test it
"""
import os
import shutil
import torch
from models.funie_generator import FUnIEGenerator, load_funie_model

print("=" * 60)
print("FUNIE-GAN PRE-TRAINED MODEL SETUP")
print("=" * 60)

# Paths
source_model = "funie-gan/FUnIE-GAN-master/PyTorch/models/funie_generator.pth"
dest_dir = "checkpoints"
dest_model = os.path.join(dest_dir, "funie_generator.pth")

# Create checkpoints directory
os.makedirs(dest_dir, exist_ok=True)

# Copy model
if os.path.exists(source_model):
    print(f"\n✅ Found pre-trained model at: {source_model}")
    print(f"📋 Copying to: {dest_model}")
    shutil.copy2(source_model, dest_model)
    print("✅ Model copied successfully!")
else:
    print(f"\n❌ Model not found at: {source_model}")
    print("Please check the path.")
    exit(1)

# Test loading the model
print("\n" + "=" * 60)
print("TESTING MODEL LOADING")
print("=" * 60)

device = 'cuda' if torch.cuda.is_available() else 'cpu'
print(f"Device: {device}")

try:
    model = load_funie_model(dest_model, device)
    print("✅ Model loaded successfully!")
    
    # Test with dummy input
    print("\nTesting model inference...")
    dummy_input = torch.randn(1, 3, 256, 256).to(device)
    with torch.no_grad():
        output = model(dummy_input)
    
    print(f"✅ Input shape: {dummy_input.shape}")
    print(f"✅ Output shape: {output.shape}")
    print(f"✅ Output range: [{output.min():.3f}, {output.max():.3f}]")
    
    # Count parameters
    total_params = sum(p.numel() for p in model.parameters())
    print(f"✅ Total parameters: {total_params:,}")
    
    print("\n" + "=" * 60)
    print("✅ SETUP COMPLETE!")
    print("=" * 60)
    print("\nNext steps:")
    print("1. Run: python test_enhancer.py")
    print("2. Run: python app.py")
    print("3. Open frontend: http://localhost:3000")
    
except Exception as e:
    print(f"\n❌ Error: {e}")
    print("\nTroubleshooting:")
    print("- Check if PyTorch is installed: pip install torch torchvision")
    print("- Verify model file is not corrupted")
    exit(1)
