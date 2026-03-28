# Backend Integration Guide - FuNIE-GAN

## Current Status: ✅ INTEGRATED (But Disabled by Default)

FuNIE-GAN **IS** integrated with your backend, but uses the **classical method by default** for better general performance.

---

## How It Works

### Backend Architecture

```
app.py (FastAPI)
    ↓
models/image_enhancer.py (UnderwaterEnhancer)
    ↓
    ├─→ Classical Method (Default)
    │   └─→ CLAHE + Color Correction + Sharpening
    │
    └─→ Neural Network (Optional)
        └─→ FuNIE-GAN (models/funie_generator.py)
```

### Current Configuration

**File**: `underwater-ai-backend/app.py`

```python
# Environment variables control which method is used
USE_NEURAL_NETWORK = os.getenv('USE_NEURAL_NETWORK', 'false').lower() == 'true'
MODEL_PATH = os.getenv('MODEL_PATH', 'funie-gan/FUnIE-GAN-master/PyTorch/models/funie_generator.pth')

# Create enhancer instance
enhancer = UnderwaterEnhancer(
    model_path=MODEL_PATH if USE_NEURAL_NETWORK else None,
    use_neural_network=USE_NEURAL_NETWORK
)
```

**Default**: Classical method (USE_NEURAL_NETWORK=false)
**Optional**: FuNIE-GAN (USE_NEURAL_NETWORK=true)

---

## How to Enable FuNIE-GAN

### Method 1: Using Batch Script (Windows)

**Option A: Start with FuNIE-GAN**
```bash
cd underwater-ai-backend
start_with_funie.bat
```

**Option B: Start with Classical Method**
```bash
cd underwater-ai-backend
start_classical.bat
```

### Method 2: Using Environment Variables

**Windows (CMD)**:
```cmd
cd underwater-ai-backend
set USE_NEURAL_NETWORK=true
set MODEL_PATH=funie-gan/FUnIE-GAN-master/PyTorch/models/funie_generator.pth
venv\Scripts\activate
python app.py
```

**Windows (PowerShell)**:
```powershell
cd underwater-ai-backend
$env:USE_NEURAL_NETWORK="true"
$env:MODEL_PATH="funie-gan/FUnIE-GAN-master/PyTorch/models/funie_generator.pth"
.\venv\Scripts\Activate.ps1
python app.py
```

### Method 3: Modify Code Directly

Edit `underwater-ai-backend/app.py`:

```python
# Change this line:
USE_NEURAL_NETWORK = os.getenv('USE_NEURAL_NETWORK', 'false').lower() == 'true'

# To this:
USE_NEURAL_NETWORK = os.getenv('USE_NEURAL_NETWORK', 'true').lower() == 'true'
```

Then restart the backend.

---

## Verification

### Check Backend Status

**1. Start the backend**:
```bash
cd underwater-ai-backend
python app.py
```

**2. Check the startup message**:
```
Using enhanced classical method (better for most underwater images)
```
OR
```
Using FuNIE-GAN model on cuda/cpu
```

**3. Test the API**:
```bash
curl http://localhost:5000/
```

Response will show:
```json
{
  "status": "online",
  "model_type": "classical"  // or "funie"
}
```

### Test Enhancement

**Using curl**:
```bash
curl -X POST -F "file=@test_image.jpg" http://localhost:5000/api/enhance --output enhanced.jpg
```

**Using Python**:
```python
import requests

with open('test_image.jpg', 'rb') as f:
    response = requests.post(
        'http://localhost:5000/api/enhance',
        files={'file': f}
    )

with open('enhanced.jpg', 'wb') as f:
    f.write(response.content)

# Check which method was used
print(response.headers.get('X-Method'))
```

---

## Comparison: Classical vs FuNIE-GAN

| Feature | Classical Method | FuNIE-GAN |
|---------|-----------------|-----------|
| **Speed** | Very Fast | Fast |
| **GPU Required** | ❌ No | ✅ Recommended |
| **Quality** | Good | Better (with pretrained) |
| **Consistency** | High | Medium |
| **Best For** | General use | Specific underwater scenes |
| **Setup** | None | Model file needed |

### When to Use Each:

**Classical Method** (Default):
- ✅ No GPU available
- ✅ Fast processing needed
- ✅ General underwater images
- ✅ Production deployment

**FuNIE-GAN**:
- ✅ GPU available
- ✅ Specific underwater scenes (similar to EUVP dataset)
- ✅ Want neural network enhancement
- ✅ Testing/comparison

---

## Integration Points

### 1. Flask/FastAPI Endpoint
**File**: `underwater-ai-backend/app.py`
**Endpoint**: `POST /api/enhance`
**Usage**: Automatically uses configured method

### 2. Direct Python Usage
```python
from models.image_enhancer import UnderwaterEnhancer

# Classical method
enhancer = UnderwaterEnhancer(use_neural_network=False)
enhanced, metrics = enhancer.enhance('input.jpg')

# FuNIE-GAN method
enhancer = UnderwaterEnhancer(
    model_path='funie-gan/FUnIE-GAN-master/PyTorch/models/funie_generator.pth',
    use_neural_network=True
)
enhanced, metrics = enhancer.enhance('input.jpg')
```

### 3. React Frontend
**File**: `src/pages/Enhancement.js`
**Integration**: Calls `/api/enhance` endpoint
**Note**: Frontend doesn't need to know which method is used

---

## Troubleshooting

### Issue: "Model not found"
**Solution**: Check model path is correct
```bash
# Verify file exists
dir underwater-ai-backend\funie-gan\FUnIE-GAN-master\PyTorch\models\funie_generator.pth
```

### Issue: "CUDA out of memory"
**Solution**: Use CPU instead
```python
enhancer = UnderwaterEnhancer(
    model_path='...',
    device='cpu',
    use_neural_network=True
)
```

### Issue: Backend uses wrong method
**Solution**: Check environment variables
```bash
# Windows CMD
echo %USE_NEURAL_NETWORK%

# Windows PowerShell
echo $env:USE_NEURAL_NETWORK
```

---

## Future Integration

### When Attention U-Net Training Completes:

1. Download trained model: `attention_unet_best.pth`
2. Copy to: `underwater-ai-backend/checkpoints/`
3. Update `models/image_enhancer.py` to support Attention U-Net
4. Set environment variable: `MODEL_TYPE=attention_unet`

### When Segmentation Model Completes:

1. Download trained model: `deeplabv3plus_best.pth`
2. Create new endpoint: `/api/segment`
3. Integrate with threat detection

---

## Summary

**✅ YES, FuNIE-GAN is integrated with your backend!**

- **Default**: Classical method (no setup needed)
- **Optional**: FuNIE-GAN (set USE_NEURAL_NETWORK=true)
- **Future**: Attention U-Net (when training completes)

To enable FuNIE-GAN right now:
```bash
cd underwater-ai-backend
start_with_funie.bat
```

Or wait for your Attention U-Net training to complete for even better results!
