import React, { useState, useCallback } from 'react';
import { useDropzone } from 'react-dropzone';
import { Upload, Download, Zap, Image as ImageIcon, RotateCcw, Shield, Eye } from 'lucide-react';

const API = 'http://localhost:8000';

const CLASS_COLORS = {
  'Background': '#000000',
  'Human Divers': '#0000FF',
  'Aquatic Plants': '#00FF00',
  'Wrecks/Ruins': '#FFFF00',
  'Robots': '#FF0000',
  'Reefs': '#00FFFF',
  'Fish': '#800080',
  'Sea-floor': '#FFFFFF'
};

const Enhancement = () => {
  const [selectedImage, setSelectedImage] = useState(null);
  const [selectedFile, setSelectedFile] = useState(null);
  const [enhancedImage, setEnhancedImage] = useState(null);
  const [segmentedImage, setSegmentedImage] = useState(null);
  const [threats, setThreats] = useState([]);
  const [distribution, setDistribution] = useState({});
  const [isProcessing, setIsProcessing] = useState(false);
  const [processingStep, setProcessingStep] = useState('');
  const [metrics, setMetrics] = useState(null);
  const [error, setError] = useState(null);
  const [activeTab, setActiveTab] = useState('enhanced');

  const onDrop = useCallback((acceptedFiles) => {
    const file = acceptedFiles[0];
    if (file) {
      setSelectedFile(file);
      const reader = new FileReader();
      reader.onload = () => {
        setSelectedImage(reader.result);
        setEnhancedImage(null);
        setSegmentedImage(null);
        setThreats([]);
        setDistribution({});
        setMetrics(null);
        setError(null);
      };
      reader.readAsDataURL(file);
    }
  }, []);

  const { getRootProps, getInputProps, isDragActive } = useDropzone({
    onDrop,
    accept: { 'image/*': ['.jpeg', '.jpg', '.png', '.bmp'] },
    multiple: false
  });

  const handleAnalyze = async () => {
    if (!selectedFile) return;
    setIsProcessing(true);
    setError(null);

    try {
      const formData = new FormData();
      formData.append('file', selectedFile);

      // Step 1: Enhance
      setProcessingStep('Enhancing image with Attention U-Net...');
      const enhanceRes = await fetch(`${API}/api/enhance`, { method: 'POST', body: formData });
      if (!enhanceRes.ok) throw new Error('Enhancement failed');

      const enhancedBlob = await enhanceRes.blob();
      setEnhancedImage(URL.createObjectURL(enhancedBlob));
      setMetrics({
        method: enhanceRes.headers.get('X-Method') || 'Attention U-Net',
        processingTime: parseFloat(enhanceRes.headers.get('X-Processing-Time')) || 0
      });

      // Step 2: Segment
      setProcessingStep('Segmenting with DeepLabV3+...');
      const segFormData = new FormData();
      segFormData.append('file', selectedFile);
      const segRes = await fetch(`${API}/api/segment`, { method: 'POST', body: segFormData });

      if (segRes.ok) {
        const segBlob = await segRes.blob();
        setSegmentedImage(URL.createObjectURL(segBlob));

        // Parse threats from headers
        const threatHeader = segRes.headers.get('X-Threat-Details');
        const distHeader = segRes.headers.get('X-Distribution');
        if (threatHeader) {
          try { setThreats(JSON.parse(threatHeader.replace(/'/g, '"'))); } catch {}
        }
        if (distHeader) {
          try { setDistribution(JSON.parse(distHeader.replace(/'/g, '"'))); } catch {}
        }
      }

      setProcessingStep('');
    } catch (err) {
      setError('Failed to process image. Make sure backend is running on port 8000.');
    } finally {
      setIsProcessing(false);
      setProcessingStep('');
    }
  };

  const reset = () => {
    setSelectedImage(null);
    setSelectedFile(null);
    setEnhancedImage(null);
    setSegmentedImage(null);
    setThreats([]);
    setDistribution({});
    setMetrics(null);
    setError(null);
    setActiveTab('enhanced');
  };

  return (
    <div className="min-h-screen bg-slate-900 p-6">
      <div className="max-w-7xl mx-auto">
        <div className="mb-8">
          <h1 className="text-3xl font-bold text-white mb-2">Underwater AI Analysis</h1>
          <p className="text-gray-400">Enhancement (89% SSIM) + Segmentation (95% Accuracy) + Threat Detection</p>
        </div>

        {/* Model Status */}
        <div className="grid grid-cols-2 gap-4 mb-6">
          <div className="glass-effect rounded-lg p-4 flex items-center space-x-3">
            <div className="w-3 h-3 rounded-full bg-green-400"></div>
            <div>
              <p className="text-white text-sm font-medium">Attention U-Net</p>
              <p className="text-gray-400 text-xs">Enhancement • 89% SSIM</p>
            </div>
          </div>
          <div className="glass-effect rounded-lg p-4 flex items-center space-x-3">
            <div className="w-3 h-3 rounded-full bg-green-400"></div>
            <div>
              <p className="text-white text-sm font-medium">DeepLabV3+</p>
              <p className="text-gray-400 text-xs">Segmentation • 95% Accuracy</p>
            </div>
          </div>
        </div>

        {/* Upload Area */}
        {!selectedImage && (
          <div
            {...getRootProps()}
            className={`glass-effect rounded-lg p-12 text-center cursor-pointer border-2 border-dashed transition-colors ${
              isDragActive ? 'border-blue-500 bg-blue-500/10' : 'border-slate-600 hover:border-slate-500'
            }`}
          >
            <input {...getInputProps()} />
            <Upload className="h-16 w-16 text-blue-400 mx-auto mb-4" />
            <h3 className="text-xl font-semibold text-white mb-2">
              {isDragActive ? 'Drop image here' : 'Upload Underwater Image'}
            </h3>
            <p className="text-gray-400">Drag & drop or click to select • JPEG, PNG, BMP</p>
          </div>
        )}

        {/* Processing Area */}
        {selectedImage && (
          <div className="space-y-6">
            {/* Action Buttons */}
            <div className="flex items-center justify-between">
              <h3 className="text-lg font-semibold text-white">Analysis Results</h3>
              <div className="flex space-x-3">
                <button
                  onClick={handleAnalyze}
                  disabled={isProcessing}
                  className="btn-primary disabled:opacity-50 flex items-center space-x-2"
                >
                  {isProcessing ? (
                    <><div className="animate-spin rounded-full h-4 w-4 border-b-2 border-white" /><span>{processingStep || 'Processing...'}</span></>
                  ) : (
                    <><Zap className="h-4 w-4" /><span>Analyze Image</span></>
                  )}
                </button>
                <button onClick={reset} className="btn-secondary flex items-center space-x-2">
                  <RotateCcw className="h-4 w-4" /><span>Reset</span>
                </button>
              </div>
            </div>

            {error && (
              <div className="p-4 bg-red-500/10 border border-red-500 rounded-lg">
                <p className="text-red-400 text-sm">{error}</p>
              </div>
            )}

            {/* Image Display */}
            <div className="glass-effect rounded-lg p-6">
              {/* Tabs */}
              {(enhancedImage || segmentedImage) && (
                <div className="flex space-x-2 mb-4">
                  <button
                    onClick={() => setActiveTab('original')}
                    className={`px-4 py-2 rounded-lg text-sm font-medium transition-colors ${
                      activeTab === 'original' ? 'bg-blue-600 text-white' : 'bg-slate-700 text-gray-300 hover:bg-slate-600'
                    }`}
                  >
                    Original
                  </button>
                  <button
                    onClick={() => setActiveTab('enhanced')}
                    className={`px-4 py-2 rounded-lg text-sm font-medium transition-colors ${
                      activeTab === 'enhanced' ? 'bg-blue-600 text-white' : 'bg-slate-700 text-gray-300 hover:bg-slate-600'
                    }`}
                  >
                    Enhanced
                  </button>
                  {segmentedImage && (
                    <button
                      onClick={() => setActiveTab('segmented')}
                      className={`px-4 py-2 rounded-lg text-sm font-medium transition-colors ${
                        activeTab === 'segmented' ? 'bg-blue-600 text-white' : 'bg-slate-700 text-gray-300 hover:bg-slate-600'
                      }`}
                    >
                      Segmented
                    </button>
                  )}
                </div>
              )}

              {/* Image View */}
              <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                <div>
                  <h4 className="text-sm font-medium text-gray-300 mb-2 flex items-center space-x-2">
                    <ImageIcon className="h-4 w-4" /><span>Original</span>
                  </h4>
                  <div className="bg-slate-800 rounded-lg overflow-hidden aspect-video">
                    <img src={selectedImage} alt="Original" className="w-full h-full object-cover" />
                  </div>
                </div>

                <div>
                  <h4 className="text-sm font-medium text-gray-300 mb-2 flex items-center space-x-2">
                    {activeTab === 'segmented' ? <Eye className="h-4 w-4" /> : <Zap className="h-4 w-4" />}
                    <span>{activeTab === 'segmented' ? 'Segmented' : 'Enhanced'}</span>
                  </h4>
                  <div className="bg-slate-800 rounded-lg overflow-hidden aspect-video">
                    {activeTab === 'segmented' && segmentedImage ? (
                      <img src={segmentedImage} alt="Segmented" className="w-full h-full object-cover" />
                    ) : enhancedImage ? (
                      <img src={enhancedImage} alt="Enhanced" className="w-full h-full object-cover" />
                    ) : (
                      <div className="w-full h-full flex items-center justify-center">
                        <p className="text-gray-500 text-sm">
                          {isProcessing ? processingStep : 'Click "Analyze Image" to process'}
                        </p>
                      </div>
                    )}
                  </div>
                </div>
              </div>

              {/* Metrics */}
              {metrics && (
                <div className="mt-4 grid grid-cols-2 gap-4">
                  <div className="text-center p-3 rounded-lg bg-slate-800/50">
                    <p className="text-lg font-bold text-green-400">{metrics.processingTime.toFixed(2)}s</p>
                    <p className="text-xs text-gray-400">Processing Time</p>
                  </div>
                  <div className="text-center p-3 rounded-lg bg-slate-800/50">
                    <p className="text-lg font-bold text-blue-400">89%</p>
                    <p className="text-xs text-gray-400">Enhancement SSIM</p>
                  </div>
                </div>
              )}
            </div>

            {/* Threats */}
            {threats.length > 0 && (
              <div className="glass-effect rounded-lg p-6">
                <h4 className="text-sm font-semibold text-red-400 mb-4 flex items-center space-x-2">
                  <Shield className="h-4 w-4" /><span>⚠️ Threats Detected ({threats.length})</span>
                </h4>
                <div className="space-y-2">
                  {threats.map((t, i) => (
                    <div key={i} className="flex items-center justify-between p-3 rounded-lg bg-red-500/10 border border-red-500/20">
                      <div className="flex items-center space-x-3">
                        <div className={`w-2 h-2 rounded-full ${t.severity === 'high' ? 'bg-red-500' : 'bg-yellow-500'}`}></div>
                        <span className="text-white font-medium">{t.type}</span>
                      </div>
                      <div className="text-right">
                        <span className={`text-xs px-2 py-1 rounded ${t.severity === 'high' ? 'bg-red-500/20 text-red-400' : 'bg-yellow-500/20 text-yellow-400'}`}>
                          {t.severity.toUpperCase()}
                        </span>
                        <p className="text-gray-400 text-xs mt-1">{t.coverage_percent}% coverage</p>
                      </div>
                    </div>
                  ))}
                </div>
              </div>
            )}

            {/* Class Distribution */}
            {Object.keys(distribution).length > 0 && (
              <div className="glass-effect rounded-lg p-6">
                <h4 className="text-sm font-semibold text-gray-300 mb-4">Scene Composition</h4>
                <div className="space-y-2">
                  {Object.entries(distribution)
                    .filter(([, v]) => v > 0.5)
                    .sort(([, a], [, b]) => b - a)
                    .map(([cls, pct]) => (
                      <div key={cls} className="flex items-center space-x-3">
                        <div className="w-3 h-3 rounded-full flex-shrink-0" style={{ backgroundColor: CLASS_COLORS[cls] || '#888' }}></div>
                        <span className="text-gray-300 text-sm flex-1">{cls}</span>
                        <div className="flex items-center space-x-2">
                          <div className="w-24 bg-slate-700 rounded-full h-1.5">
                            <div className="h-1.5 rounded-full bg-blue-500" style={{ width: `${Math.min(pct, 100)}%` }}></div>
                          </div>
                          <span className="text-gray-400 text-xs w-10 text-right">{pct.toFixed(1)}%</span>
                        </div>
                      </div>
                    ))}
                </div>
              </div>
            )}

            {/* Download */}
            {enhancedImage && (
              <div className="flex space-x-3">
                <a href={enhancedImage} download="enhanced.jpg" className="flex-1 btn-primary flex items-center justify-center space-x-2">
                  <Download className="h-4 w-4" /><span>Download Enhanced</span>
                </a>
                {segmentedImage && (
                  <a href={segmentedImage} download="segmented.jpg" className="flex-1 btn-secondary flex items-center justify-center space-x-2">
                    <Download className="h-4 w-4" /><span>Download Segmented</span>
                  </a>
                )}
              </div>
            )}
          </div>
        )}
      </div>
    </div>
  );
};

export default Enhancement;
