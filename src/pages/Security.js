import React, { useState } from 'react';
import { 
  Shield, 
  AlertTriangle, 
  Eye, 
  Target,
  Clock,
  MapPin,
  Filter,
  Search
} from 'lucide-react';

const Security = () => {
  const [selectedThreat, setSelectedThreat] = useState(null);
  const [filterLevel, setFilterLevel] = useState('all');
  const [searchTerm, setSearchTerm] = useState('');

  const threats = [
    {
      id: 'T001',
      type: 'Unidentified Object',
      level: 'high',
      confidence: 0.92,
      location: 'Zone A-3, Port Entrance',
      timestamp: '2 minutes ago',
      description: 'Large metallic object detected moving at 2.3 knots',
      coordinates: { lat: 40.7128, lng: -74.0060 },
      camera: 'CAM-001',
      status: 'active'
    },
    {
      id: 'T002',
      type: 'Unauthorized Diver',
      level: 'medium',
      confidence: 0.78,
      location: 'Zone B-1, Harbor Deep',
      timestamp: '15 minutes ago',
      description: 'Human figure detected near restricted area',
      coordinates: { lat: 40.7130, lng: -74.0058 },
      camera: 'CAM-003',
      status: 'investigating'
    },
    {
      id: 'T003',
      type: 'Suspicious Vessel',
      level: 'low',
      confidence: 0.65,
      location: 'Zone C-2, Outer Perimeter',
      timestamp: '1 hour ago',
      description: 'Small craft loitering in restricted waters',
      coordinates: { lat: 40.7125, lng: -74.0065 },
      camera: 'CAM-005',
      status: 'resolved'
    },
    {
      id: 'T004',
      type: 'Equipment Anomaly',
      level: 'medium',
      confidence: 0.84,
      location: 'Zone A-1, Submarine Grid',
      timestamp: '3 hours ago',
      description: 'Unusual sonar signature detected',
      coordinates: { lat: 40.7132, lng: -74.0062 },
      camera: 'CAM-002',
      status: 'monitoring'
    }
  ];

  const getThreatColor = (level) => {
    switch (level) {
      case 'high':
        return 'text-red-400 bg-red-500/10 border-red-500/20';
      case 'medium':
        return 'text-yellow-400 bg-yellow-500/10 border-yellow-500/20';
      case 'low':
        return 'text-green-400 bg-green-500/10 border-green-500/20';
      default:
        return 'text-gray-400 bg-gray-500/10 border-gray-500/20';
    }
  };

  const getStatusColor = (status) => {
    switch (status) {
      case 'active':
        return 'bg-red-500';
      case 'investigating':
        return 'bg-yellow-500';
      case 'monitoring':
        return 'bg-blue-500';
      case 'resolved':
        return 'bg-green-500';
      default:
        return 'bg-gray-500';
    }
  };

  const filteredThreats = threats.filter(threat => {
    const matchesFilter = filterLevel === 'all' || threat.level === filterLevel;
    const matchesSearch = threat.type.toLowerCase().includes(searchTerm.toLowerCase()) ||
                         threat.location.toLowerCase().includes(searchTerm.toLowerCase());
    return matchesFilter && matchesSearch;
  });

  return (
    <div className="min-h-screen bg-slate-900 p-6">
      <div className="max-w-7xl mx-auto">
        {/* Header */}
        <div className="mb-8">
          <h1 className="text-3xl font-bold text-white mb-2">
            Security Threat Analysis
          </h1>
          <p className="text-gray-400">
            Real-time threat detection and behavioral analysis system
          </p>
        </div>

        {/* Stats Overview */}
        <div className="grid grid-cols-1 md:grid-cols-4 gap-6 mb-8">
          <div className="glass-effect rounded-lg p-6">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-sm font-medium text-gray-400 mb-1">Active Threats</p>
                <p className="text-2xl font-bold text-red-400">2</p>
              </div>
              <AlertTriangle className="h-8 w-8 text-red-400" />
            </div>
          </div>
          
          <div className="glass-effect rounded-lg p-6">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-sm font-medium text-gray-400 mb-1">Under Investigation</p>
                <p className="text-2xl font-bold text-yellow-400">1</p>
              </div>
              <Eye className="h-8 w-8 text-yellow-400" />
            </div>
          </div>
          
          <div className="glass-effect rounded-lg p-6">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-sm font-medium text-gray-400 mb-1">Detection Accuracy</p>
                <p className="text-2xl font-bold text-green-400">94.7%</p>
              </div>
              <Target className="h-8 w-8 text-green-400" />
            </div>
          </div>
          
          <div className="glass-effect rounded-lg p-6">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-sm font-medium text-gray-400 mb-1">Response Time</p>
                <p className="text-2xl font-bold text-blue-400">1.2m</p>
              </div>
              <Clock className="h-8 w-8 text-blue-400" />
            </div>
          </div>
        </div>

        <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
          {/* Threat List */}
          <div className="lg:col-span-2">
            <div className="glass-effect rounded-lg p-6">
              <div className="flex items-center justify-between mb-6">
                <h3 className="text-lg font-semibold text-white">Threat Detection Feed</h3>
                <div className="flex items-center space-x-4">
                  {/* Search */}
                  <div className="relative">
                    <Search className="absolute left-3 top-1/2 transform -translate-y-1/2 h-4 w-4 text-gray-400" />
                    <input
                      type="text"
                      placeholder="Search threats..."
                      value={searchTerm}
                      onChange={(e) => setSearchTerm(e.target.value)}
                      className="pl-10 pr-4 py-2 bg-slate-700 border border-slate-600 rounded-lg text-white text-sm focus:outline-none focus:ring-2 focus:ring-ocean-500"
                    />
                  </div>
                  
                  {/* Filter */}
                  <select
                    value={filterLevel}
                    onChange={(e) => setFilterLevel(e.target.value)}
                    className="bg-slate-700 border border-slate-600 rounded-lg px-3 py-2 text-white text-sm focus:outline-none focus:ring-2 focus:ring-ocean-500"
                  >
                    <option value="all">All Levels</option>
                    <option value="high">High Risk</option>
                    <option value="medium">Medium Risk</option>
                    <option value="low">Low Risk</option>
                  </select>
                </div>
              </div>

              <div className="space-y-4">
                {filteredThreats.map((threat) => (
                  <div
                    key={threat.id}
                    onClick={() => setSelectedThreat(threat)}
                    className={`p-4 rounded-lg border cursor-pointer transition-all duration-200 hover:bg-slate-800/50 ${
                      selectedThreat?.id === threat.id ? 'bg-slate-800/70 border-ocean-500' : 'bg-slate-800/30 border-slate-700'
                    }`}
                  >
                    <div className="flex items-start justify-between mb-2">
                      <div className="flex items-center space-x-3">
                        <div className={`px-2 py-1 rounded text-xs font-medium border ${getThreatColor(threat.level)}`}>
                          {threat.level.toUpperCase()}
                        </div>
                        <h4 className="font-semibold text-white">{threat.type}</h4>
                        <div className={`w-2 h-2 rounded-full ${getStatusColor(threat.status)}`} />
                      </div>
                      <span className="text-xs text-gray-400">{threat.timestamp}</span>
                    </div>
                    
                    <p className="text-sm text-gray-300 mb-2">{threat.description}</p>
                    
                    <div className="flex items-center justify-between text-xs text-gray-400">
                      <div className="flex items-center space-x-4">
                        <span className="flex items-center space-x-1">
                          <MapPin className="h-3 w-3" />
                          <span>{threat.location}</span>
                        </span>
                        <span className="flex items-center space-x-1">
                          <Eye className="h-3 w-3" />
                          <span>{threat.camera}</span>
                        </span>
                      </div>
                      <span>Confidence: {(threat.confidence * 100).toFixed(0)}%</span>
                    </div>
                  </div>
                ))}
              </div>
            </div>
          </div>

          {/* Threat Details */}
          <div>
            {selectedThreat ? (
              <div className="glass-effect rounded-lg p-6">
                <div className="flex items-center justify-between mb-4">
                  <h3 className="text-lg font-semibold text-white">Threat Details</h3>
                  <div className={`px-2 py-1 rounded text-xs font-medium border ${getThreatColor(selectedThreat.level)}`}>
                    {selectedThreat.level.toUpperCase()}
                  </div>
                </div>

                <div className="space-y-4">
                  <div>
                    <label className="text-sm font-medium text-gray-400">Threat ID</label>
                    <p className="text-white">{selectedThreat.id}</p>
                  </div>
                  
                  <div>
                    <label className="text-sm font-medium text-gray-400">Type</label>
                    <p className="text-white">{selectedThreat.type}</p>
                  </div>
                  
                  <div>
                    <label className="text-sm font-medium text-gray-400">Location</label>
                    <p className="text-white">{selectedThreat.location}</p>
                  </div>
                  
                  <div>
                    <label className="text-sm font-medium text-gray-400">Detection Time</label>
                    <p className="text-white">{selectedThreat.timestamp}</p>
                  </div>
                  
                  <div>
                    <label className="text-sm font-medium text-gray-400">Confidence Level</label>
                    <div className="flex items-center space-x-2">
                      <div className="flex-1 bg-slate-700 rounded-full h-2">
                        <div 
                          className="bg-ocean-500 h-2 rounded-full transition-all duration-300"
                          style={{ width: `${selectedThreat.confidence * 100}%` }}
                        />
                      </div>
                      <span className="text-white text-sm">{(selectedThreat.confidence * 100).toFixed(0)}%</span>
                    </div>
                  </div>
                  
                  <div>
                    <label className="text-sm font-medium text-gray-400">Status</label>
                    <div className="flex items-center space-x-2">
                      <div className={`w-2 h-2 rounded-full ${getStatusColor(selectedThreat.status)}`} />
                      <span className="text-white capitalize">{selectedThreat.status}</span>
                    </div>
                  </div>
                  
                  <div>
                    <label className="text-sm font-medium text-gray-400">Description</label>
                    <p className="text-white text-sm">{selectedThreat.description}</p>
                  </div>
                </div>

                <div className="mt-6 space-y-2">
                  <button className="w-full btn-primary">
                    Investigate Threat
                  </button>
                  <button className="w-full btn-secondary">
                    Mark as False Positive
                  </button>
                  <button className="w-full btn-secondary">
                    Export Report
                  </button>
                </div>
              </div>
            ) : (
              <div className="glass-effect rounded-lg p-6">
                <div className="text-center">
                  <Shield className="h-12 w-12 text-gray-500 mx-auto mb-4" />
                  <h3 className="text-lg font-semibold text-white mb-2">Select a Threat</h3>
                  <p className="text-gray-400 text-sm">
                    Click on a threat from the list to view detailed information and available actions.
                  </p>
                </div>
              </div>
            )}
          </div>
        </div>
      </div>
    </div>
  );
};

export default Security;