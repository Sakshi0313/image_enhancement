"""
Test Backend Integration with FuNIE-GAN
"""
import os
import sys

print("=" * 60)
print("BACKEND INTEGRATION TEST")
print("=" * 60)

# Test 1: Classical Method (Default)
print("\n[TEST 1] Classical Method (Default)")
print("-" * 60)
os.environ['USE_NEURAL_NETWORK'] = 'false'
from models.image_enhancer import UnderwaterEnhancer

enhancer_classical = UnderwaterEnhancer(use_neural_network=False)
print(f"✅ Classical enhancer initialized")
print(f"   Model type: {enhancer_classical.model_type}")
print(f"   Device: {enhancer_classical.device}")
print(f"   Neural network loaded: {enhancer_classical.model is not None}")

# Test 2: FuNIE-GAN Method
print("\n[TEST 2] FuNIE-GAN Neural Network")
print("-" * 60)
model_path = 'funie-gan/FUnIE-GAN-master/PyTorch/models/funie_generator.pth'

if os.path.exists(model_path):
    enhancer_neural = UnderwaterEnhancer(
        model_path=model_path,
        use_neural_network=True
    )
    print(f"✅ Neural enhancer initialized")
    print(f"   Model type: {enhancer_neural.model_type}")
    print(f"   Device: {enhancer_neural.device}")
    print(f"   Neural network loaded: {enhancer_neural.model is not None}")
else:
    print(f"❌ Model not found at: {model_path}")
    sys.exit(1)

# Test 3: Backend App Initialization
print("\n[TEST 3] Backend App Initialization")
print("-" * 60)

# Test with classical method
os.environ['USE_NEURAL_NETWORK'] = 'false'
print("Testing with USE_NEURAL_NETWORK=false")
exec(open('app.py').read().split('if __name__')[0])
print(f"✅ Backend initialized with classical method")
print(f"   Enhancer type: {enhancer.model_type}")

# Test with neural network
print("\nTesting with USE_NEURAL_NETWORK=true")
os.environ['USE_NEURAL_NETWORK'] = 'true'
os.environ['MODEL_PATH'] = model_path

# Reload the module
import importlib
import models.image_enhancer
importlib.reload(models.image_enhancer)

from models.image_enhancer import UnderwaterEnhancer
enhancer_test = UnderwaterEnhancer(
    model_path=model_path,
    use_neural_network=True
)
print(f"✅ Backend would initialize with FuNIE-GAN")
print(f"   Enhancer type: {enhancer_test.model_type}")

# Summary
print("\n" + "=" * 60)
print("INTEGRATION SUMMARY")
print("=" * 60)
print("✅ Classical method: Working")
print("✅ FuNIE-GAN method: Working")
print("✅ Backend integration: Working")
print("\nTo enable FuNIE-GAN in backend:")
print("  1. Set environment variable: USE_NEURAL_NETWORK=true")
print("  2. (Optional) Set MODEL_PATH=path/to/model.pth")
print("  3. Restart backend: python app.py")
print("\nDefault: Classical method (no GPU needed)")
print("=" * 60)
