import React from 'react';
import { 
  Server, 
  Cpu, 
  HardDrive, 
  Wifi, 
  Battery,
  Thermometer,
  Activity
} from 'lucide-react';

const SystemStatus = () => {
  const systemMetrics = [
    {
      name: 'AI Processing Unit',
      icon: Cpu,
      status: 'online',
      value: '78%',
      description: 'GPU Utilization'
    },
    {
      name: 'Storage System',
      icon: HardDrive,
      status: 'online',
      value: '2.4TB',
      description: 'Available Space'
    },
    {
      name: 'Network Status',
      icon: Wifi,
      status: 'online',
      value: '1.2Gbps',
      description: 'Bandwidth Usage'
    },
    {
      name: 'Power Systems',
      icon: Battery,
      status: 'warning',
      value: '89%',
      description: 'UPS Charge'
    },
    {
      name: 'Temperature',
      icon: Thermometer,
      status: 'online',
      value: '42°C',
      description: 'System Temp'
    },
    {
      name: 'Edge Devices',
      icon: Server,
      status: 'online',
      value: '12/14',
      description: 'Devices Online'
    }
  ];

  const getStatusColor = (status) => {
    switch (status) {
      case 'online':
        return 'text-green-400 bg-green-500/10';
      case 'warning':
        return 'text-yellow-400 bg-yellow-500/10';
      case 'offline':
        return 'text-red-400 bg-red-500/10';
      default:
        return 'text-gray-400 bg-gray-500/10';
    }
  };

  const getStatusIndicator = (status) => {
    switch (status) {
      case 'online':
        return 'bg-green-500';
      case 'warning':
        return 'bg-yellow-500';
      case 'offline':
        return 'bg-red-500';
      default:
        return 'bg-gray-500';
    }
  };

  return (
    <div className="glass-effect rounded-lg p-6">
      <div className="flex items-center justify-between mb-6">
        <h3 className="text-lg font-semibold text-white">System Status</h3>
        <Activity className="h-5 w-5 text-ocean-400" />
      </div>

      <div className="space-y-4">
        {systemMetrics.map((metric, index) => {
          const Icon = metric.icon;
          return (
            <div
              key={index}
              className="flex items-center justify-between p-3 rounded-lg bg-slate-800/50 hover:bg-slate-800/70 transition-colors duration-200"
            >
              <div className="flex items-center space-x-3">
                <div className={`p-2 rounded-lg ${getStatusColor(metric.status)}`}>
                  <Icon className="h-4 w-4" />
                </div>
                <div>
                  <p className="text-sm font-medium text-white">
                    {metric.name}
                  </p>
                  <p className="text-xs text-gray-400">
                    {metric.description}
                  </p>
                </div>
              </div>
              <div className="flex items-center space-x-2">
                <span className="text-sm font-semibold text-white">
                  {metric.value}
                </span>
                <div className={`w-2 h-2 rounded-full ${getStatusIndicator(metric.status)} animate-pulse`} />
              </div>
            </div>
          );
        })}
      </div>

      {/* System Health Summary */}
      <div className="mt-6 p-4 rounded-lg bg-gradient-to-r from-green-500/10 to-ocean-500/10 border border-green-500/20">
        <div className="flex items-center justify-between">
          <div>
            <p className="text-sm font-medium text-green-400">System Health</p>
            <p className="text-xs text-gray-400">All critical systems operational</p>
          </div>
          <div className="text-right">
            <p className="text-lg font-bold text-green-400">98.7%</p>
            <p className="text-xs text-gray-400">Overall Score</p>
          </div>
        </div>
      </div>

      {/* Quick Actions */}
      <div className="mt-4 grid grid-cols-2 gap-2">
        <button className="btn-secondary text-xs py-2">
          Run Diagnostics
        </button>
        <button className="btn-secondary text-xs py-2">
          View Logs
        </button>
      </div>
    </div>
  );
};

export default SystemStatus;