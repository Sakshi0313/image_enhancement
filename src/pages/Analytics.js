import React, { useState, useEffect } from 'react';
import { BarChart2, Zap, Shield, Target, Activity, Award } from 'lucide-react';

const API = 'http://localhost:8000';

const Analytics = () => {
  const [stats, setStats] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetch(`${API}/api/stats`)
      .then(r => r.json())
      .then(data => { setStats(data); setLoading(false); })
      .catch(() => setLoading(false));
  }, []);

  return (
    <div className="min-h-screen bg-slate-950 p-6">
      <div className="max-w-7xl mx-auto">

        {/* Header */}
        <div className="mb-8">
          <h1 className="text-3xl font-bold text-white mb-2">Analytics Dashboard</h1>
          <p className="text-slate-400">Model performance metrics and training results</p>
        </div>

        {/* Live Stats */}
        <div className="grid grid-cols-2 md:grid-cols-4 gap-4 mb-8">
          {[
            { label: 'Images Processed', value: loading ? '...' : stats?.images_processed ?? 0, icon: Activity, color: 'text-sky-400', border: 'border-sky-500/20' },
            { label: 'Enhancement SSIM', value: '89.0%', icon: Zap, color: 'text-green-400', border: 'border-green-500/20' },
            { label: 'Segmentation Acc', value: '95.3%', icon: Shield, color: 'text-purple-400', border: 'border-purple-500/20' },
            { label: 'Seg IoU Score', value: '64.9%', icon: Target, color: 'text-yellow-400', border: 'border-yellow-500/20' },
          ].map((item, i) => (
            <div key={i} className={`glass-effect rounded-xl p-5 border ${item.border}`}>
              <div className="flex items-center justify-between mb-2">
                <p className="text-slate-400 text-sm">{item.label}</p>
                <item.icon className={`h-5 w-5 ${item.color}`} />
              </div>
              <p className={`text-2xl font-bold ${item.color}`}>{item.value}</p>
            </div>
          ))}
        </div>

        {/* Model Cards */}
        <div className="grid grid-cols-1 md:grid-cols-2 gap-6">

          {/* Enhancement Model */}
          <div className="glass-effect rounded-2xl p-6 gradient-card-blue">
            <div className="flex items-center space-x-3 mb-4">
              <Zap className="h-5 w-5 text-sky-400" />
              <h3 className="text-lg font-semibold text-white">Attention U-Net</h3>
              <span className="badge-blue">Enhancement</span>
            </div>
            <div className="grid grid-cols-2 gap-3 mb-4">
              {[
                { label: 'Final SSIM', value: '89.0%', color: 'text-green-400' },
                { label: 'Final PSNR', value: '24.31 dB', color: 'text-sky-400' },
                { label: 'Parameters', value: '31M', color: 'text-purple-400' },
                { label: 'Training Epochs', value: '52', color: 'text-yellow-400' },
              ].map((m, i) => (
                <div key={i} className="bg-slate-800/50 rounded-lg p-3 text-center">
                  <p className={`text-lg font-bold ${m.color}`}>{m.value}</p>
                  <p className="text-xs text-slate-400">{m.label}</p>
                </div>
              ))}
            </div>
            <div>
              <div className="flex justify-between text-xs text-slate-400 mb-1">
                <span>SSIM Progress</span><span className="text-sky-400">89.0%</span>
              </div>
              <div className="metric-bar">
                <div className="metric-fill bg-gradient-to-r from-sky-600 to-blue-500" style={{ width: '89%' }}></div>
              </div>
            </div>
          </div>

          {/* Segmentation Model */}
          <div className="glass-effect rounded-2xl p-6 gradient-card-green">
            <div className="flex items-center space-x-3 mb-4">
              <Shield className="h-5 w-5 text-emerald-400" />
              <h3 className="text-lg font-semibold text-white">DeepLabV3+</h3>
              <span className="badge-green">Segmentation</span>
            </div>
            <div className="grid grid-cols-2 gap-3 mb-4">
              {[
                { label: 'Pixel Accuracy', value: '95.3%', color: 'text-green-400' },
                { label: 'Mean IoU', value: '64.9%', color: 'text-purple-400' },
                { label: 'Classes', value: '8', color: 'text-sky-400' },
                { label: 'Training Epochs', value: '28', color: 'text-yellow-400' },
              ].map((m, i) => (
                <div key={i} className="bg-slate-800/50 rounded-lg p-3 text-center">
                  <p className={`text-lg font-bold ${m.color}`}>{m.value}</p>
                  <p className="text-xs text-slate-400">{m.label}</p>
                </div>
              ))}
            </div>
            <div>
              <div className="flex justify-between text-xs text-slate-400 mb-1">
                <span>Pixel Accuracy</span><span className="text-emerald-400">95.3%</span>
              </div>
              <div className="metric-bar">
                <div className="metric-fill bg-gradient-to-r from-emerald-600 to-teal-500" style={{ width: '95.3%' }}></div>
              </div>
            </div>
          </div>
        </div>

      </div>
    </div>
  );
};

export default Analytics;
