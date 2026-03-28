"""
Compare original and enhanced images side by side
"""
import cv2
import numpy as np
from PIL import Image
import os

def compare_images(original_path, enhanced_path):
    """Compare original and enhanced images"""
    print("=" * 60)
    print("IMAGE COMPARISON")
    print("=" * 60)
    
    # Read images
    original = cv2.imread(original_path)
    enhanced = cv2.imread(enhanced_path)
    
    if original is None:
        print(f"❌ Could not read original: {original_path}")
        return
    
    if enhanced is None:
        print(f"❌ Could not read enhanced: {enhanced_path}")
        return
    
    # Convert to RGB
    original_rgb = cv2.cvtColor(original, cv2.COLOR_BGR2RGB)
    enhanced_rgb = cv2.cvtColor(enhanced, cv2.COLOR_BGR2RGB)
    
    # Calculate metrics
    orig_brightness = np.mean(original_rgb)
    enh_brightness = np.mean(enhanced_rgb)
    
    orig_contrast = np.std(original_rgb)
    enh_contrast = np.std(enhanced_rgb)
    
    # Color channel analysis
    orig_red = np.mean(original_rgb[:,:,0])
    orig_green = np.mean(original_rgb[:,:,1])
    orig_blue = np.mean(original_rgb[:,:,2])
    
    enh_red = np.mean(enhanced_rgb[:,:,0])
    enh_green = np.mean(enhanced_rgb[:,:,1])
    enh_blue = np.mean(enhanced_rgb[:,:,2])
    
    print(f"\n📸 Original Image: {os.path.basename(original_path)}")
    print(f"   Brightness: {orig_brightness:.2f}")
    print(f"   Contrast: {orig_contrast:.2f}")
    print(f"   RGB: R={orig_red:.1f}, G={orig_green:.1f}, B={orig_blue:.1f}")
    
    print(f"\n✨ Enhanced Image: {os.path.basename(enhanced_path)}")
    print(f"   Brightness: {enh_brightness:.2f} ({'+' if enh_brightness > orig_brightness else ''}{enh_brightness - orig_brightness:.2f})")
    print(f"   Contrast: {enh_contrast:.2f} ({'+' if enh_contrast > orig_contrast else ''}{enh_contrast - orig_contrast:.2f})")
    print(f"   RGB: R={enh_red:.1f}, G={enh_green:.1f}, B={enh_blue:.1f}")
    
    print(f"\n📊 Changes:")
    print(f"   Brightness: {'+' if enh_brightness > orig_brightness else ''}{((enh_brightness - orig_brightness) / orig_brightness * 100):.1f}%")
    print(f"   Contrast: {'+' if enh_contrast > orig_contrast else ''}{((enh_contrast - orig_contrast) / orig_contrast * 100):.1f}%")
    print(f"   Red channel: {'+' if enh_red > orig_red else ''}{((enh_red - orig_red) / orig_red * 100):.1f}%")
    print(f"   Green channel: {'+' if enh_green > orig_green else ''}{((enh_green - orig_green) / orig_green * 100):.1f}%")
    print(f"   Blue channel: {'+' if enh_blue > orig_blue else ''}{((enh_blue - orig_blue) / orig_blue * 100):.1f}%")
    
    # Quality assessment
    print(f"\n✅ Quality Assessment:")
    if enh_brightness > orig_brightness:
        print(f"   ✅ Brightness improved")
    else:
        print(f"   ⚠️ Brightness decreased")
    
    if enh_red > orig_red:
        print(f"   ✅ Red channel boosted (good for underwater)")
    else:
        print(f"   ⚠️ Red channel not boosted")
    
    if enh_blue < orig_blue:
        print(f"   ✅ Blue cast reduced (good for underwater)")
    else:
        print(f"   ⚠️ Blue cast not reduced")
    
    # Create side-by-side comparison
    h1, w1 = original_rgb.shape[:2]
    h2, w2 = enhanced_rgb.shape[:2]
    
    # Resize if needed
    if h1 != h2 or w1 != w2:
        enhanced_rgb = cv2.resize(enhanced_rgb, (w1, h1))
    
    # Create comparison image
    comparison = np.hstack([original_rgb, enhanced_rgb])
    comparison_pil = Image.fromarray(comparison)
    
    # Save comparison
    comparison_path = 'results/comparison.jpg'
    comparison_pil.save(comparison_path)
    print(f"\n💾 Saved comparison to: {comparison_path}")
    print("=" * 60)


if __name__ == "__main__":
    # Test with the enhanced image
    original = "datasets/EUVP_organized/test/degraded/underwater_dark_264377_00033442.jpg"
    enhanced = "results/test_enhanced.jpg"
    
    if os.path.exists(original) and os.path.exists(enhanced):
        compare_images(original, enhanced)
    else:
        print("❌ Test images not found")
        print(f"   Original: {original}")
        print(f"   Enhanced: {enhanced}")
