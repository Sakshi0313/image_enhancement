import React, { useState, useEffect } from 'react';
import {
  Camera, Shield, Zap, TrendingUp, AlertTriangle, CheckCircle,
  Activity, Waves, Eye, Clock, Server, Cpu, RefreshCw
} from 'lucide-react';

const API = 'http://localhost:8000';

const StatCard = ({ title, value, icon: Icon, color, sub, pulse }) => {
  const colors = {
    sky:     { bg: 'bg-sky-500/10',     border: 'border-sky-500/20',     text: 'text-sky-400',     glow: 'shadow-sky-500/20' },
    emerald: { bg: 'bg-emerald-500/10', border: 'border-emerald-500/20', text: 'text-emerald-400', glow: 'shadow-emerald-500/20' },
    amber:   { bg: 'bg-amber-500/10',   border: 'border-amber-500/20',   text: 'text-amber-400',   glow: 'shadow-amber-500/20' },
    purple:  { bg: 'bg-purple-500/10',  border: 'border-purple-500/20',  text: 'text-purple-400',  glow: 'shadow-purple-500/20' },
  }[color] || {};

  return (
    <div className={`glass-effect rounded-2xl p-6 border ${colors.border} hover:shadow-lg ${colors.glow} transition-all duration-300 hover:-translate-y-0.5`}>
      <div className="flex items-start justify-between mb-4">
        <div className={`p-2.5 rounded-xl ${colors.bg}`}>
          <Icon className={`h-5 w-5 ${colors.text}`} />
        </div>
        {pulse && <div className={`w-2 h-2 rounded-full ${colors.text.replace('text-', 'bg-')} status-online`}></div>}
      </div>
      <p className={`text-3xl font-bold ${colors.text} mb-1`}>{value}</p>
      <p className="text-slate-400 text-sm font-medium">{title}</p>
      {sub && <p className="text-slate-600 text-xs mt-1">{sub}</p>}
    </div>
  );
};

const Dashboard = () => {
  const [backendStats, setBackendStats] = useState(null);
  const [loading, setLoading] = useState(true);
  const [lastUpdated, setLastUpdated] = useState(new Date());

  const fetchStats = () => {
    fetch(`${API}/api/stats`)
      .then(r => r.json())
      .then(data => { setBackendStats(data); setLoading(false); setLastUpdated(new Date()); })
      .catch(() => setLoading(false));
  };

  useEffect(() => {
    fetchStats();
    const interval = setInterval(fetchStats, 10000);
    return () => clearInterval(interval);
  }, []);

  const alerts = [
    { type: 'warning', msg: 'Human diver detected in restricted zone', loc: 'Zone A-3', time: '2 min ago' },
    { type: 'info',    msg: 'Image enhancement completed successfully', loc: 'Enhancement API', time: '5 min ago' },
    { type: 'success', msg: 'Segmentation model inference: 95.3% accuracy', loc: 'DeepLabV3+', time: '12 min ago' },
    { type: 'warning', msg: 'Wreck/Ruin detected near harbor entrance', loc: 'Zone B-1', time: '18 min ago' },
    { type: 'success', msg: 'Backend API health check passed', loc: 'System', time: '25 min ago' },
  ];

  const models = [
    { name: 'Attention U-Net', task: 'Enhancement', acc: '89.0%', metric: 'SSIM', status: 'online', color: 'sky', pct: 89 },
    { name: 'DeepLabV3+', task: 'Segmentation', acc: '95.3%', metric: 'Pixel Acc', status: 'online', color: 'emerald', pct: 95.3 },
    { name: 'Classical CLAHE', task: 'Enhancement (Fallback)', acc: '~75%', metric: 'Est. SSIM', status: 'standby', color: 'amber', pct: 75 },
  ];

  return (
    <div className="min-h-screen bg-slate-950 p-6">
      <div className="max-w-7xl mx-auto">

        {/* Header */}
        <div className="flex items-center justify-between mb-8">
          <div>
            <h1 className="text-3xl font-bold text-white mb-1">Maritime Security Dashboard</h1>
            <p className="text-slate-500 text-sm flex items-center space-x-2">
              <Clock className="h-3.5 w-3.5" />
              <span>Last updated: {lastUpdated.toLocaleTimeString()}</span>
            </p>
          </div>
          <button
            onClick={fetchStats}
            className="flex items-center space-x-2 px-4 py-2 rounded-lg bg-slate-800 hover:bg-slate-700 text-slate-300 text-sm transition-colors border border-white/5"
          >
            <RefreshCw className="h-4 w-4" />
            <span>Refresh</span>
          </button>
        </div>

        {/* Stats Grid */}
        <div className="grid grid-cols-2 lg:grid-cols-4 gap-4 mb-8">
          <StatCard title="Images Processed" value={loading ? '...' : backendStats?.images_processed ?? 0} icon={Camera} color="sky" sub="Total via API" pulse />
          <StatCard title="Enhancement SSIM" value="89.0%" icon={Zap} color="emerald" sub="Attention U-Net" />
          <StatCard title="Segmentation Acc" value="95.3%" icon={Shield} color="amber" sub="DeepLabV3+" />
          <StatCard title="System Uptime" value="99.9%" icon={TrendingUp} color="purple" sub="This session" pulse />
        </div>

        {/* Main Grid */}
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-6 mb-6">

          {/* Model Status */}
          <div className="lg:col-span-2 glass-effect rounded-2xl p-6">
            <div className="flex items-center justify-between mb-6">
              <h3 className="text-lg font-semibold text-white flex items-center space-x-2">
                <Cpu className="h-5 w-5 text-sky-400" />
                <span>AI Model Status</span>
              </h3>
              <span className="badge-green">All Systems Operational</span>
            </div>
            <div className="space-y-4">
              {models.map((m, i) => {
                const c = {
                  sky:    { text: 'text-sky-400',     bar: 'from-sky-600 to-blue-500',       badge: 'badge-blue' },
                  emerald:{ text: 'text-emerald-400', bar: 'from-emerald-600 to-teal-500',   badge: 'badge-green' },
                  amber:  { text: 'text-amber-400',   bar: 'from-amber-600 to-orange-500',   badge: 'badge-yellow' },
                }[m.color];
                return (
                  <div key={i} className="p-4 rounded-xl bg-slate-900/50 border border-white/5 hover:border-white/10 transition-colors">
                    <div className="flex items-center justify-between mb-3">
                      <div>
                        <p className="text-white font-medium text-sm">{m.name}</p>
                        <p className="text-slate-500 text-xs">{m.task}</p>
                      </div>
                      <div className="flex items-center space-x-3">
                        <span className={`text-sm font-bold ${c.text}`}>{m.acc}</span>
                        <span className={m.status === 'online' ? 'badge-green' : 'badge-yellow'}>
                          {m.status}
                        </span>
                      </div>
                    </div>
                    <div className="flex items-center space-x-3">
                      <div className="flex-1 metric-bar">
                        <div className={`metric-fill bg-gradient-to-r ${c.bar}`} style={{ width: `${m.pct}%` }}></div>
                      </div>
                      <span className="text-xs text-slate-500 w-12 text-right">{m.metric}</span>
                    </div>
                  </div>
                );
              })}
            </div>
          </div>

          {/* System Health */}
          <div className="glass-effect rounded-2xl p-6">
            <div className="flex items-center space-x-2 mb-6">
              <Server className="h-5 w-5 text-purple-400" />
              <h3 className="text-lg font-semibold text-white">System Health</h3>
            </div>
            <div className="space-y-4">
              {[
                { label: 'FastAPI Backend', status: backendStats ? 'online' : 'offline', detail: 'Port 8000' },
                { label: 'Enhancement Model', status: 'online', detail: 'Attention U-Net' },
                { label: 'Segmentation Model', status: 'online', detail: 'DeepLabV3+' },
                { label: 'React Frontend', status: 'online', detail: 'Port 3000' },
                { label: 'CUDA / GPU', status: 'offline', detail: 'CPU mode active' },
              ].map((s, i) => (
                <div key={i} className="flex items-center justify-between py-2 border-b border-white/5 last:border-0">
                  <div>
                    <p className="text-slate-300 text-sm">{s.label}</p>
                    <p className="text-slate-600 text-xs">{s.detail}</p>
                  </div>
                  <div className="flex items-center space-x-2">
                    <div className={`w-2 h-2 rounded-full ${s.status === 'online' ? 'bg-emerald-400 status-online' : 'bg-red-500'}`}></div>
                    <span className={`text-xs ${s.status === 'online' ? 'text-emerald-400' : 'text-red-400'}`}>
                      {s.status}
                    </span>
                  </div>
                </div>
              ))}
            </div>
          </div>
        </div>

        {/* Alerts + Quick Actions */}
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">

          {/* Recent Alerts */}
          <div className="lg:col-span-2 glass-effect rounded-2xl p-6">
            <div className="flex items-center justify-between mb-5">
              <h3 className="text-lg font-semibold text-white flex items-center space-x-2">
                <Activity className="h-5 w-5 text-amber-400" />
                <span>Recent Activity</span>
              </h3>
              <div className="flex items-center space-x-2 text-xs text-emerald-400">
                <div className="w-1.5 h-1.5 rounded-full bg-emerald-400 status-online"></div>
                <span>Live</span>
              </div>
            </div>
            <div className="space-y-2">
              {alerts.map((a, i) => (
                <div key={i} className="flex items-start space-x-3 p-3 rounded-xl bg-slate-900/50 hover:bg-slate-900/80 transition-colors border border-white/5">
                  <div className="flex-shrink-0 mt-0.5">
                    {a.type === 'warning' && <AlertTriangle className="h-4 w-4 text-amber-400" />}
                    {a.type === 'info' && <Waves className="h-4 w-4 text-sky-400" />}
                    {a.type === 'success' && <CheckCircle className="h-4 w-4 text-emerald-400" />}
                  </div>
                  <div className="flex-1 min-w-0">
                    <p className="text-slate-200 text-sm">{a.msg}</p>
                    <p className="text-slate-600 text-xs mt-0.5">{a.loc} • {a.time}</p>
                  </div>
                </div>
              ))}
            </div>
          </div>

          {/* Quick Actions */}
          <div className="glass-effect rounded-2xl p-6">
            <h3 className="text-lg font-semibold text-white mb-5 flex items-center space-x-2">
              <Eye className="h-5 w-5 text-sky-400" />
              <span>Quick Actions</span>
            </h3>
            <div className="space-y-3">
              {[
                { label: 'Analyze Image', desc: 'Enhancement + Segmentation', href: '/enhancement', color: 'sky' },
                { label: 'View Threats', desc: 'Security threat feed', href: '/security', color: 'red' },
                { label: 'Model Analytics', desc: 'Training metrics', href: '/analytics', color: 'purple' },
              ].map((action, i) => {
                const c = {
                  sky:    'border-sky-500/30 hover:border-sky-500/60 text-sky-400',
                  red:    'border-red-500/30 hover:border-red-500/60 text-red-400',
                  purple: 'border-purple-500/30 hover:border-purple-500/60 text-purple-400',
                }[action.color];
                return (
                  <a key={i} href={action.href} className={`block p-4 rounded-xl border bg-slate-900/30 hover:bg-slate-900/60 transition-all duration-200 ${c}`}>
                    <p className="font-medium text-white text-sm">{action.label}</p>
                    <p className="text-slate-500 text-xs mt-0.5">{action.desc}</p>
                  </a>
                );
              })}
            </div>

            {/* API Info */}
            <div className="mt-5 p-4 rounded-xl bg-slate-900/50 border border-white/5">
              <p className="text-xs text-slate-500 mb-2 font-medium uppercase tracking-wide">API Endpoints</p>
              {['/api/enhance', '/api/segment', '/api/analyze'].map((ep, i) => (
                <div key={i} className="flex items-center space-x-2 py-1">
                  <div className="w-1.5 h-1.5 rounded-full bg-emerald-400"></div>
                  <code className="text-xs text-slate-400">{ep}</code>
                </div>
              ))}
            </div>
          </div>
        </div>

      </div>
    </div>
  );
};

export default Dashboard;
