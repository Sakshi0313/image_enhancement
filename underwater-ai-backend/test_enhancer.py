"""
Test script for underwater image enhancer
Tests both classical and neural network enhancement
"""
import os
import sys
from models import get_enhancer
from PIL import Image
import numpy as np

def test_classical_enhancement():
    """Test classical enhancement method"""
    print("=" * 60)
    print("TESTING CLASSICAL ENHANCEMENT")
    print("=" * 60)
    
    # Initialize enhancer without model (classical mode)
    enhancer = get_enhancer(model_path=None)
    
    print(f"✅ Enhancer initialized")
    print(f"   Method: {enhancer.model_type}")
    print(f"   Device: {enhancer.device}")
    
    # Find a test image
    test_image_path = None
    test_dirs = [
        'datasets/EUVP_organized/test/degraded',
        'datasets/SUIM_organized/test'
    ]
    
    for test_dir in test_dirs:
        if os.path.exists(test_dir):
            images = [f for f in os.listdir(test_dir) if f.endswith(('.jpg', '.jpeg', '.png'))]
            if images:
                test_image_path = os.path.join(test_dir, images[0])
                break
    
    if not test_image_path:
        print("❌ No test images found in datasets")
        print("   Please ensure datasets are organized")
        return False
    
    print(f"\n📸 Test image: {test_image_path}")
    
    # Enhance image
    try:
        enhanced, metrics = enhancer.enhance(test_image_path)
        print(f"\n✅ Enhancement successful!")
        print(f"\n📊 Metrics:")
        for key, value in metrics.items():
            print(f"   {key}: {value}")
        
        # Save result
        os.makedirs('results', exist_ok=True)
        output_path = 'results/test_enhanced.jpg'
        enhanced.save(output_path)
        print(f"\n💾 Saved to: {output_path}")
        
        return True
        
    except Exception as e:
        print(f"❌ Enhancement failed: {e}")
        import traceback
        traceback.print_exc()
        return False


def test_model_architecture():
    """Test FUnIE-GAN model architecture"""
    print("\n" + "=" * 60)
    print("TESTING MODEL ARCHITECTURE")
    print("=" * 60)
    
    try:
        import torch
        from models import FUnIEGenerator
        
        model = FUnIEGenerator()
        print(f"✅ Model created successfully")
        
        # Test forward pass
        x = torch.randn(1, 3, 256, 256)
        y = model(x)
        
        print(f"   Input shape: {x.shape}")
        print(f"   Output shape: {y.shape}")
        print(f"   Parameters: {sum(p.numel() for p in model.parameters()):,}")
        
        return True
        
    except Exception as e:
        print(f"❌ Model test failed: {e}")
        import traceback
        traceback.print_exc()
        return False


if __name__ == "__main__":
    print("\n🌊 UNDERWATER IMAGE ENHANCER TEST SUITE\n")
    
    # Test 1: Model architecture
    test1 = test_model_architecture()
    
    # Test 2: Classical enhancement
    test2 = test_classical_enhancement()
    
    # Summary
    print("\n" + "=" * 60)
    print("TEST SUMMARY")
    print("=" * 60)
    print(f"Model Architecture: {'✅ PASS' if test1 else '❌ FAIL'}")
    print(f"Classical Enhancement: {'✅ PASS' if test2 else '❌ FAIL'}")
    print("=" * 60)
    
    if test1 and test2:
        print("\n🎉 All tests passed! Ready to start backend server.")
        print("\nNext steps:")
        print("1. Install dependencies: pip install -r requirements.txt")
        print("2. Start backend: python app.py")
        print("3. Start frontend: npm start")
    else:
        print("\n⚠️ Some tests failed. Please check the errors above.")
