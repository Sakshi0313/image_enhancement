import React, { useState, useEffect } from 'react';
import { Play, Pause, Maximize, Settings, Camera } from 'lucide-react';

const LiveFeed = () => {
  const [isPlaying, setIsPlaying] = useState(true);
  const [selectedCamera, setSelectedCamera] = useState('CAM-001');
  const [enhancementMode, setEnhancementMode] = useState('adaptive');

  const cameras = [
    { id: 'CAM-001', name: 'Port Entrance', status: 'online', quality: 'HD' },
    { id: 'CAM-002', name: 'Harbor Deep', status: 'online', quality: '4K' },
    { id: 'CAM-003', name: 'Submarine Grid', status: 'warning', quality: 'HD' },
    { id: 'CAM-004', name: 'Pier Section A', status: 'online', quality: '4K' },
  ];

  const enhancementModes = [
    { id: 'adaptive', name: 'Adaptive Enhancement', description: 'AI-powered automatic optimization' },
    { id: 'clear', name: 'Clear Water', description: 'Optimized for clear conditions' },
    { id: 'turbid', name: 'Turbid Water', description: 'Enhanced for murky water' },
    { id: 'deep', name: 'Deep Water', description: 'Low-light optimization' },
  ];

  return (
    <div className="glass-effect rounded-lg p-6">
      <div className="flex items-center justify-between mb-4">
        <h3 className="text-lg font-semibold text-white">Live Enhancement Feed</h3>
        <div className="flex items-center space-x-2">
          <button
            onClick={() => setIsPlaying(!isPlaying)}
            className="p-2 rounded-lg bg-slate-700 hover:bg-slate-600 transition-colors duration-200"
          >
            {isPlaying ? (
              <Pause className="h-4 w-4 text-white" />
            ) : (
              <Play className="h-4 w-4 text-white" />
            )}
          </button>
          <button className="p-2 rounded-lg bg-slate-700 hover:bg-slate-600 transition-colors duration-200">
            <Maximize className="h-4 w-4 text-white" />
          </button>
          <button className="p-2 rounded-lg bg-slate-700 hover:bg-slate-600 transition-colors duration-200">
            <Settings className="h-4 w-4 text-white" />
          </button>
        </div>
      </div>

      {/* Camera Selection */}
      <div className="mb-4">
        <div className="flex flex-wrap gap-2">
          {cameras.map((camera) => (
            <button
              key={camera.id}
              onClick={() => setSelectedCamera(camera.id)}
              className={`px-3 py-2 rounded-lg text-sm font-medium transition-colors duration-200 flex items-center space-x-2 ${
                selectedCamera === camera.id
                  ? 'bg-ocean-600 text-white'
                  : 'bg-slate-700 text-gray-300 hover:bg-slate-600'
              }`}
            >
              <Camera className="h-4 w-4" />
              <span>{camera.name}</span>
              <div className={`w-2 h-2 rounded-full ${
                camera.status === 'online' ? 'bg-green-500' : 'bg-yellow-500'
              }`} />
            </button>
          ))}
        </div>
      </div>

      {/* Enhancement Mode Selection */}
      <div className="mb-4">
        <label className="block text-sm font-medium text-gray-300 mb-2">
          Enhancement Mode
        </label>
        <select
          value={enhancementMode}
          onChange={(e) => setEnhancementMode(e.target.value)}
          className="w-full bg-slate-700 border border-slate-600 rounded-lg px-3 py-2 text-white focus:outline-none focus:ring-2 focus:ring-ocean-500"
        >
          {enhancementModes.map((mode) => (
            <option key={mode.id} value={mode.id}>
              {mode.name} - {mode.description}
            </option>
          ))}
        </select>
      </div>

      {/* Video Feed Area */}
      <div className="relative bg-slate-800 rounded-lg overflow-hidden aspect-video mb-4">
        {/* Simulated Video Feed */}
        <div className="absolute inset-0 bg-gradient-to-br from-ocean-900 via-slate-800 to-ocean-800">
          <div className="absolute inset-0 flex items-center justify-center">
            <div className="text-center">
              <Camera className="h-16 w-16 text-ocean-400 mx-auto mb-4 animate-pulse" />
              <p className="text-white font-medium">
                {cameras.find(c => c.id === selectedCamera)?.name}
              </p>
              <p className="text-gray-400 text-sm">
                {isPlaying ? 'Live Enhancement Active' : 'Feed Paused'}
              </p>
            </div>
          </div>
        </div>

        {/* Enhancement Overlay */}
        <div className="absolute top-4 left-4 glass-effect rounded-lg px-3 py-2">
          <div className="flex items-center space-x-2">
            <div className="w-2 h-2 bg-green-500 rounded-full animate-pulse" />
            <span className="text-white text-sm font-medium">
              {enhancementModes.find(m => m.id === enhancementMode)?.name}
            </span>
          </div>
        </div>

        {/* Performance Metrics */}
        <div className="absolute bottom-4 right-4 glass-effect rounded-lg px-3 py-2">
          <div className="text-right">
            <p className="text-white text-sm font-medium">28.5 FPS</p>
            <p className="text-gray-400 text-xs">Enhancement Speed</p>
          </div>
        </div>
      </div>

      {/* Enhancement Controls */}
      <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
        <div className="text-center">
          <p className="text-2xl font-bold text-green-400">+25 dB</p>
          <p className="text-xs text-gray-400">PSNR Improvement</p>
        </div>
        <div className="text-center">
          <p className="text-2xl font-bold text-blue-400">0.85</p>
          <p className="text-xs text-gray-400">SSIM Score</p>
        </div>
        <div className="text-center">
          <p className="text-2xl font-bold text-yellow-400">Clear</p>
          <p className="text-xs text-gray-400">Water Condition</p>
        </div>
        <div className="text-center">
          <p className="text-2xl font-bold text-purple-400">5.2m</p>
          <p className="text-xs text-gray-400">Est. Depth</p>
        </div>
      </div>
    </div>
  );
};

export default LiveFeed;