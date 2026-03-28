import React, { useState } from 'react';
import { 
  MapPin, 
  AlertTriangle, 
  Shield, 
  Eye,
  Layers,
  ZoomIn
} from 'lucide-react';

const ThreatMap = () => {
  const [selectedZone, setSelectedZone] = useState(null);
  const [mapLayer, setMapLayer] = useState('threats');

  const zones = [
    {
      id: 'A1',
      name: 'Port Entrance',
      status: 'clear',
      threats: 0,
      cameras: 3,
      position: { x: 20, y: 30 }
    },
    {
      id: 'A2',
      name: 'Harbor Deep',
      status: 'warning',
      threats: 1,
      cameras: 2,
      position: { x: 60, y: 25 }
    },
    {
      id: 'B1',
      name: 'Submarine Grid',
      status: 'alert',
      threats: 2,
      cameras: 4,
      position: { x: 40, y: 60 }
    },
    {
      id: 'B2',
      name: 'Pier Section',
      status: 'clear',
      threats: 0,
      cameras: 2,
      position: { x: 80, y: 70 }
    },
    {
      id: 'C1',
      name: 'Outer Perimeter',
      status: 'monitoring',
      threats: 0,
      cameras: 5,
      position: { x: 15, y: 80 }
    }
  ];

  const getZoneColor = (status) => {
    switch (status) {
      case 'clear':
        return 'bg-green-500';
      case 'warning':
        return 'bg-yellow-500';
      case 'alert':
        return 'bg-red-500';
      case 'monitoring':
        return 'bg-blue-500';
      default:
        return 'bg-gray-500';
    }
  };

  const getZoneIcon = (status) => {
    switch (status) {
      case 'alert':
        return AlertTriangle;
      case 'warning':
        return AlertTriangle;
      default:
        return Shield;
    }
  };

  return (
    <div className="glass-effect rounded-lg p-6">
      <div className="flex items-center justify-between mb-4">
        <h3 className="text-lg font-semibold text-white">Threat Detection Map</h3>
        <div className="flex items-center space-x-2">
          <select
            value={mapLayer}
            onChange={(e) => setMapLayer(e.target.value)}
            className="bg-slate-700 border border-slate-600 rounded px-2 py-1 text-sm text-white focus:outline-none focus:ring-2 focus:ring-ocean-500"
          >
            <option value="threats">Threat Layer</option>
            <option value="cameras">Camera Coverage</option>
            <option value="depth">Depth Analysis</option>
          </select>
          <button className="p-1 rounded bg-slate-700 hover:bg-slate-600 transition-colors duration-200">
            <ZoomIn className="h-4 w-4 text-white" />
          </button>
        </div>
      </div>

      {/* Map Area */}
      <div className="relative bg-slate-800 rounded-lg h-64 mb-4 overflow-hidden">
        {/* Background Grid */}
        <div className="absolute inset-0 opacity-20">
          <svg className="w-full h-full">
            <defs>
              <pattern id="grid" width="20" height="20" patternUnits="userSpaceOnUse">
                <path d="M 20 0 L 0 0 0 20" fill="none" stroke="#374151" strokeWidth="1"/>
              </pattern>
            </defs>
            <rect width="100%" height="100%" fill="url(#grid)" />
          </svg>
        </div>

        {/* Water Areas */}
        <div className="absolute inset-0">
          <div className="absolute inset-4 bg-gradient-to-br from-ocean-900/30 via-ocean-800/20 to-ocean-700/30 rounded-lg" />
        </div>

        {/* Zone Markers */}
        {zones.map((zone) => {
          const Icon = getZoneIcon(zone.status);
          return (
            <div
              key={zone.id}
              className="absolute transform -translate-x-1/2 -translate-y-1/2 cursor-pointer"
              style={{
                left: `${zone.position.x}%`,
                top: `${zone.position.y}%`
              }}
              onClick={() => setSelectedZone(zone)}
            >
              <div className={`w-4 h-4 rounded-full ${getZoneColor(zone.status)} animate-pulse`} />
              <div className="absolute -top-8 left-1/2 transform -translate-x-1/2 whitespace-nowrap">
                <span className="text-xs text-white bg-slate-900/80 px-2 py-1 rounded">
                  {zone.id}
                </span>
              </div>
            </div>
          );
        })}

        {/* Coverage Areas (when camera layer is selected) */}
        {mapLayer === 'cameras' && zones.map((zone) => (
          <div
            key={`coverage-${zone.id}`}
            className="absolute transform -translate-x-1/2 -translate-y-1/2 pointer-events-none"
            style={{
              left: `${zone.position.x}%`,
              top: `${zone.position.y}%`
            }}
          >
            <div className="w-16 h-16 bg-ocean-500/20 rounded-full border border-ocean-500/40" />
          </div>
        ))}
      </div>

      {/* Zone Details */}
      {selectedZone && (
        <div className="mb-4 p-4 rounded-lg bg-slate-800/50 border border-slate-700">
          <div className="flex items-center justify-between mb-2">
            <h4 className="font-semibold text-white">{selectedZone.name}</h4>
            <span className={`px-2 py-1 rounded text-xs font-medium ${
              selectedZone.status === 'clear' ? 'bg-green-500/20 text-green-400' :
              selectedZone.status === 'warning' ? 'bg-yellow-500/20 text-yellow-400' :
              selectedZone.status === 'alert' ? 'bg-red-500/20 text-red-400' :
              'bg-blue-500/20 text-blue-400'
            }`}>
              {selectedZone.status.toUpperCase()}
            </span>
          </div>
          <div className="grid grid-cols-2 gap-4 text-sm">
            <div className="flex items-center space-x-2">
              <AlertTriangle className="h-4 w-4 text-red-400" />
              <span className="text-gray-300">Threats: {selectedZone.threats}</span>
            </div>
            <div className="flex items-center space-x-2">
              <Eye className="h-4 w-4 text-blue-400" />
              <span className="text-gray-300">Cameras: {selectedZone.cameras}</span>
            </div>
          </div>
        </div>
      )}

      {/* Legend */}
      <div className="grid grid-cols-2 gap-2 text-xs">
        <div className="flex items-center space-x-2">
          <div className="w-3 h-3 bg-green-500 rounded-full" />
          <span className="text-gray-300">Clear</span>
        </div>
        <div className="flex items-center space-x-2">
          <div className="w-3 h-3 bg-yellow-500 rounded-full" />
          <span className="text-gray-300">Warning</span>
        </div>
        <div className="flex items-center space-x-2">
          <div className="w-3 h-3 bg-red-500 rounded-full" />
          <span className="text-gray-300">Alert</span>
        </div>
        <div className="flex items-center space-x-2">
          <div className="w-3 h-3 bg-blue-500 rounded-full" />
          <span className="text-gray-300">Monitoring</span>
        </div>
      </div>
    </div>
  );
};

export default ThreatMap;