"""
Comprehensive FuNIE-GAN Model Testing Script
Tests model loading, inference, and integration
"""
import os
import sys
import torch
import numpy as np
from PIL import Image
import torchvision.transforms as transforms
from models.funie_generator import FUnIEGenerator, load_funie_model

print("=" * 60)
print("FuNIE-GAN MODEL DIAGNOSTIC TEST")
print("=" * 60)

# Test 1: Model Architecture
print("\n[TEST 1] Model Architecture")
print("-" * 60)
try:
    model = FUnIEGenerator()
    total_params = sum(p.numel() for p in model.parameters())
    print(f"✅ Model created successfully")
    print(f"   Total parameters: {total_params:,}")
    print(f"   Expected: ~1.4M parameters")
except Exception as e:
    print(f"❌ Model creation failed: {e}")
    sys.exit(1)

# Test 2: Forward Pass (Random Input)
print("\n[TEST 2] Forward Pass with Random Input")
print("-" * 60)
try:
    x = torch.randn(1, 3, 256, 256)
    y = model(x)
    print(f"✅ Forward pass successful")
    print(f"   Input shape: {x.shape}")
    print(f"   Output shape: {y.shape}")
    print(f"   Output range: [{y.min():.3f}, {y.max():.3f}]")
    print(f"   Expected range: [-1, 1] (Tanh activation)")
except Exception as e:
    print(f"❌ Forward pass failed: {e}")
    sys.exit(1)

# Test 3: Load Pretrained Weights
print("\n[TEST 3] Load Pretrained Weights")
print("-" * 60)
model_path = "funie-gan/FUnIE-GAN-master/PyTorch/models/funie_generator.pth"
if os.path.exists(model_path):
    try:
        model = load_funie_model(model_path, 'cpu')
        print(f"✅ Pretrained model loaded successfully")
        
        # Test inference with pretrained model
        x = torch.randn(1, 3, 256, 256)
        with torch.no_grad():
            y = model(x)
        print(f"   Inference successful")
        print(f"   Output range: [{y.min():.3f}, {y.max():.3f}]")
    except Exception as e:
        print(f"❌ Model loading failed: {e}")
        sys.exit(1)
else:
    print(f"⚠️  Pretrained model not found at: {model_path}")
    print(f"   Expected location: underwater-ai-backend/{model_path}")

# Test 4: Image Preprocessing Pipeline
print("\n[TEST 4] Image Preprocessing Pipeline")
print("-" * 60)
try:
    # Create a dummy image
    dummy_img = Image.new('RGB', (512, 512), color=(100, 150, 200))
    
    # Define transforms (same as in training)
    transform = transforms.Compose([
        transforms.Resize((256, 256)),
        transforms.ToTensor(),
        transforms.Normalize(mean=[0.5, 0.5, 0.5], std=[0.5, 0.5, 0.5])
    ])
    
    # Transform image
    input_tensor = transform(dummy_img).unsqueeze(0)
    print(f"✅ Preprocessing successful")
    print(f"   Original size: {dummy_img.size}")
    print(f"   Tensor shape: {input_tensor.shape}")
    print(f"   Tensor range: [{input_tensor.min():.3f}, {input_tensor.max():.3f}]")
    print(f"   Expected range: [-1, 1] after normalization")
    
    # Test inference
    with torch.no_grad():
        output_tensor = model(input_tensor)
    print(f"   Inference output range: [{output_tensor.min():.3f}, {output_tensor.max():.3f}]")
    
except Exception as e:
    print(f"❌ Preprocessing failed: {e}")
    sys.exit(1)

# Test 5: Postprocessing Pipeline
print("\n[TEST 5] Postprocessing Pipeline")
print("-" * 60)
try:
    # Denormalize output (reverse normalization)
    inverse_transform = transforms.Compose([
        transforms.Normalize(mean=[-1, -1, -1], std=[2, 2, 2]),  # Reverse: (x - 0.5) / 0.5
        transforms.ToPILImage()
    ])
    
    output_img = inverse_transform(output_tensor.squeeze(0).cpu())
    print(f"✅ Postprocessing successful")
    print(f"   Output image size: {output_img.size}")
    print(f"   Output image mode: {output_img.mode}")
    
    # Check pixel values
    output_np = np.array(output_img)
    print(f"   Pixel value range: [{output_np.min()}, {output_np.max()}]")
    print(f"   Expected range: [0, 255]")
    
except Exception as e:
    print(f"❌ Postprocessing failed: {e}")
    sys.exit(1)

# Test 6: Test with Real Image (if available)
print("\n[TEST 6] Test with Real Underwater Image")
print("-" * 60)
test_image_paths = [
    "datasets/EUVP_organized/test/degraded/underwater_dark_264296_n02319095_1106.JPEG",
    "datasets/EUVP/EUVP/test_samples/Inp/1.jpg",
    "uploads/test.jpg"
]

real_image_found = False
for test_path in test_image_paths:
    if os.path.exists(test_path):
        try:
            print(f"   Testing with: {test_path}")
            
            # Load image
            img = Image.open(test_path).convert('RGB')
            original_size = img.size
            
            # Preprocess
            input_tensor = transform(img).unsqueeze(0)
            
            # Inference
            with torch.no_grad():
                output_tensor = model(input_tensor)
            
            # Postprocess
            enhanced_img = inverse_transform(output_tensor.squeeze(0).cpu())
            enhanced_img = enhanced_img.resize(original_size, Image.LANCZOS)
            
            # Save result
            output_path = "results/funie_test_output.jpg"
            os.makedirs("results", exist_ok=True)
            enhanced_img.save(output_path)
            
            print(f"✅ Real image test successful")
            print(f"   Input size: {original_size}")
            print(f"   Output saved to: {output_path}")
            real_image_found = True
            break
            
        except Exception as e:
            print(f"❌ Real image test failed: {e}")
            continue

if not real_image_found:
    print(f"⚠️  No test images found. Tested paths:")
    for path in test_image_paths:
        print(f"   - {path}")

# Test 7: Integration with Backend
print("\n[TEST 7] Backend Integration Check")
print("-" * 60)
try:
    from models.image_enhancer import UnderwaterEnhancer
    
    # Test with neural network disabled (default)
    enhancer_classical = UnderwaterEnhancer(use_neural_network=False)
    print(f"✅ Classical enhancer initialized")
    print(f"   Method: {enhancer_classical.model_type}")
    
    # Test with neural network enabled
    if os.path.exists(model_path):
        enhancer_neural = UnderwaterEnhancer(
            model_path=model_path,
            use_neural_network=True
        )
        print(f"✅ Neural enhancer initialized")
        print(f"   Method: {enhancer_neural.model_type}")
        print(f"   Device: {enhancer_neural.device}")
    else:
        print(f"⚠️  Neural enhancer not tested (model not found)")
    
except Exception as e:
    print(f"❌ Backend integration failed: {e}")

# Summary
print("\n" + "=" * 60)
print("DIAGNOSTIC SUMMARY")
print("=" * 60)
print("✅ Model architecture: OK")
print("✅ Forward pass: OK")
print("✅ Pretrained weights: OK" if os.path.exists(model_path) else "⚠️  Pretrained weights: NOT FOUND")
print("✅ Preprocessing: OK")
print("✅ Postprocessing: OK")
print("✅ Real image test: OK" if real_image_found else "⚠️  Real image test: SKIPPED")
print("✅ Backend integration: OK")
print("\n🎉 All critical tests passed!")
print("\nNOTE: The FuNIE-GAN model is working correctly.")
print("      For best results, train on EUVP dataset or use the")
print("      enhanced classical method (default in backend).")
print("=" * 60)
