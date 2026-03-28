# SUIM Dataset Guide for Kaggle Training

## Quick Answer: YES! Use Existing Dataset on Kaggle

**Don't upload manually** - Search for existing SUIM dataset on Kaggle or download directly in notebook.

---

## Option 1: Use Existing Kaggle Dataset (RECOMMENDED)

### Steps:

1. **Open your Kaggle notebook**
2. **Click "Add Data" button** (right sidebar)
3. **Search for**: `SUIM` or `underwater segmentation`
4. **Add the dataset** to your notebook
5. **Update the path** in the training notebook

### Common SUIM Dataset Names on Kaggle:
- "SUIM Underwater Segmentation"
- "Semantic Segmentation Underwater Imagery"
- "SUIM Dataset"

### Update Path in Notebook:
```python
# If dataset is at /kaggle/input/suim-dataset/
DATA_DIR = '/kaggle/input/suim-dataset'

# Or check the exact path after adding
!ls /kaggle/input/
```

---

## Option 2: Download Directly in Notebook

### Method A: From Official Source

Add this cell to your Kaggle notebook:

```python
# Download SUIM dataset from official source
!wget http://irvlab.cs.umn.edu/resources/suim-dataset/train_val.zip
!unzip train_val.zip -d /kaggle/working/SUIM/
!rm train_val.zip

DATA_DIR = '/kaggle/working/SUIM'
```

### Method B: From GitHub

```python
# Clone SUIM repository
!git clone https://github.com/xahidbuffon/SUIM.git
!cd SUIM && unzip data/train_val.zip -d /kaggle/working/

DATA_DIR = '/kaggle/working/train_val'
```

---

## Option 3: Use Kaggle API (If Dataset Exists)

```python
# Install kaggle API
!pip install kaggle -q

# Download dataset (replace with actual dataset name)
!kaggle datasets download -d username/suim-dataset
!unzip suim-dataset.zip -d /kaggle/working/

DATA_DIR = '/kaggle/working'
```

---

## SUIM Dataset Structure

After downloading, the structure should be:

```
SUIM/
├── train_val/
│   ├── images/          # RGB images
│   │   ├── a_*.jpg
│   │   ├── b_*.jpg
│   │   └── ...
│   └── masks/           # Segmentation masks
│       ├── a_*.bmp
│       ├── b_*.bmp
│       └── ...
└── TEST/
    ├── images/
    └── masks/
```

### Dataset Info:
- **Total Images**: 1,525 (train/val) + 110 (test)
- **Image Sizes**: Various (1906×1080, 1280×720, 640×480, 256×256)
- **Mask Format**: 8-bit grayscale BMP (pixel values 0-7)
- **Classes**: 8 categories

---

## Class Labels

| Value | Class Name | Description |
|-------|------------|-------------|
| 0 | Background | Water, sky |
| 1 | Human Divers | Scuba divers |
| 2 | Aquatic Plants | Seaweed, kelp |
| 3 | Wrecks/Ruins | Shipwrecks, structures |
| 4 | Robots | ROVs, AUVs |
| 5 | Reefs | Coral reefs |
| 6 | Fish | Marine vertebrates |
| 7 | Sea-floor | Ocean bottom |

---

## Verification

After adding/downloading the dataset, verify it:

```python
import os

# Check structure
print("Dataset structure:")
print(f"Images: {len(os.listdir(os.path.join(DATA_DIR, 'train_val/images')))} files")
print(f"Masks: {len(os.listdir(os.path.join(DATA_DIR, 'train_val/masks')))} files")

# Check a sample
import cv2
import matplotlib.pyplot as plt

img = cv2.imread(os.path.join(DATA_DIR, 'train_val/images/a_0001.jpg'))
mask = cv2.imread(os.path.join(DATA_DIR, 'train_val/masks/a_0001.bmp'), 0)

print(f"Image shape: {img.shape}")
print(f"Mask shape: {mask.shape}")
print(f"Mask unique values: {np.unique(mask)}")

# Visualize
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 6))
ax1.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
ax1.set_title('Image')
ax2.imshow(mask, cmap='tab10')
ax2.set_title('Mask')
plt.show()
```

---

## Recommended Approach

**For your case:**

1. ✅ **Search Kaggle datasets** for "SUIM" first
2. ✅ If found, **add it directly** to your notebook
3. ✅ If not found, **download in notebook** using Option 2A
4. ✅ **Update DATA_DIR** in training notebook
5. ✅ **Run training** on second Kaggle account

---

## Training Notebook Setup

### File: `KAGGLE_SEGMENTATION_TRAINING.ipynb`

**What to update:**

```python
# Line ~50: Update this path
DATA_DIR = '/kaggle/input/suim-dataset'  # Change to your path

# Check available datasets
!ls /kaggle/input/
```

### Expected Training Time:
- **Epochs**: 100 (with early stopping)
- **Time per epoch**: ~5-8 minutes
- **Total time**: 8-12 hours
- **Expected results**: IoU 0.70+, Accuracy 85%+

---

## Parallel Training Strategy

Since you have 2 Kaggle accounts:

### Account 1: Image Enhancement (RUNNING)
- ✅ Currently at Epoch 6
- ✅ EUVP dataset already added
- ✅ Expected completion: 20-30 more epochs

### Account 2: Segmentation (START NOW)
- 📝 Search for SUIM dataset on Kaggle
- 📝 Add to new notebook
- 📝 Upload `KAGGLE_SEGMENTATION_TRAINING.ipynb`
- 📝 Update DATA_DIR path
- 📝 Start training

**Both will run simultaneously!**

---

## Troubleshooting

### Issue: "Dataset not found"
**Solution**: Check the exact path after adding dataset
```python
!ls /kaggle/input/
!ls /kaggle/input/your-dataset-name/
```

### Issue: "Images and masks count mismatch"
**Solution**: SUIM masks are .bmp files, images are .jpg
```python
# The notebook handles this automatically
mask_name = img_name.replace('.jpg', '.bmp')
```

### Issue: "Out of memory"
**Solution**: Reduce batch size
```python
BATCH_SIZE = 4  # Instead of 8
```

---

## Summary

**✅ YES, use existing SUIM dataset on Kaggle!**

**Steps:**
1. Open Kaggle notebook
2. Click "Add Data"
3. Search "SUIM"
4. Add dataset
5. Update path in training notebook
6. Start training

**No manual upload needed!** This saves hours of upload time.

---

## Official Links

- **Dataset Homepage**: http://irvlab.cs.umn.edu/resources/suim-dataset
- **GitHub**: https://github.com/xahidbuffon/SUIM
- **Paper**: [Semantic Segmentation of Underwater Imagery (IROS 2020)](https://arxiv.org/abs/2004.01241)

---

## Next Steps

1. Search for SUIM on Kaggle datasets
2. If found, add to notebook and start training
3. If not found, use download method in notebook
4. Monitor both trainings (enhancement + segmentation)
5. Download both models when complete
