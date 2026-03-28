import React, { useState, useEffect } from 'react';
import { Link, useLocation } from 'react-router-dom';
import { Waves, Home, Image, Shield, LayoutDashboard, BarChart2, Menu, X, Activity } from 'lucide-react';

const Navbar = () => {
  const [isOpen, setIsOpen] = useState(false);
  const [scrolled, setScrolled] = useState(false);
  const [backendOnline, setBackendOnline] = useState(false);
  const location = useLocation();

  useEffect(() => {
    const handleScroll = () => setScrolled(window.scrollY > 20);
    window.addEventListener('scroll', handleScroll);
    return () => window.removeEventListener('scroll', handleScroll);
  }, []);

  useEffect(() => {
    fetch('http://localhost:8000/api/health')
      .then(r => r.ok ? setBackendOnline(true) : setBackendOnline(false))
      .catch(() => setBackendOnline(false));
  }, []);

  const navigation = [
    { name: 'Home', href: '/', icon: Home },
    { name: 'Dashboard', href: '/dashboard', icon: LayoutDashboard },
    { name: 'Enhancement', href: '/enhancement', icon: Image },
    { name: 'Security', href: '/security', icon: Shield },
    { name: 'Analytics', href: '/analytics', icon: BarChart2 },
  ];

  const isActive = (path) => location.pathname === path;

  return (
    <nav className={`fixed top-0 left-0 right-0 z-50 transition-all duration-300 ${
      scrolled
        ? 'bg-slate-950/95 backdrop-blur-xl border-b border-white/10 shadow-2xl'
        : 'bg-slate-950/80 backdrop-blur-md border-b border-white/5'
    }`}>
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex items-center justify-between h-16">

          {/* Logo */}
          <Link to="/" className="flex items-center space-x-3 group">
            <div className="relative">
              <div className="absolute inset-0 bg-sky-500/30 rounded-lg blur-md group-hover:bg-sky-500/50 transition-all duration-300"></div>
              <div className="relative p-1.5 rounded-lg bg-sky-500/10 border border-sky-500/30">
                <Waves className="h-6 w-6 text-sky-400" />
              </div>
            </div>
            <div>
              <span className="text-lg font-bold text-white tracking-tight">AquaSecure</span>
              <span className="text-lg font-bold text-sky-400 tracking-tight"> AI</span>
            </div>
          </Link>

          {/* Desktop Navigation */}
          <div className="hidden md:flex items-center space-x-1">
            {navigation.map((item) => {
              const Icon = item.icon;
              const active = isActive(item.href);
              return (
                <Link
                  key={item.name}
                  to={item.href}
                  className={`relative px-3 py-2 rounded-lg text-sm font-medium flex items-center space-x-2 transition-all duration-200 group ${
                    active
                      ? 'text-white bg-sky-600/20 border border-sky-500/30'
                      : 'text-gray-400 hover:text-white hover:bg-white/5'
                  }`}
                >
                  {active && (
                    <span className="absolute inset-0 rounded-lg bg-sky-500/10 blur-sm"></span>
                  )}
                  <Icon className={`h-4 w-4 relative z-10 ${active ? 'text-sky-400' : 'group-hover:text-sky-400 transition-colors'}`} />
                  <span className="relative z-10">{item.name}</span>
                  {active && (
                    <span className="absolute bottom-0 left-1/2 -translate-x-1/2 w-1 h-1 bg-sky-400 rounded-full"></span>
                  )}
                </Link>
              );
            })}
          </div>

          {/* Right side - Status + Mobile */}
          <div className="flex items-center space-x-3">
            {/* Backend Status */}
            <div className={`hidden md:flex items-center space-x-2 px-3 py-1.5 rounded-full text-xs font-medium border ${
              backendOnline
                ? 'bg-emerald-500/10 border-emerald-500/30 text-emerald-400'
                : 'bg-red-500/10 border-red-500/30 text-red-400'
            }`}>
              <Activity className="h-3 w-3" />
              <span>{backendOnline ? 'API Online' : 'API Offline'}</span>
              <div className={`w-1.5 h-1.5 rounded-full ${backendOnline ? 'status-online' : 'bg-red-500'}`}></div>
            </div>

            {/* Mobile menu button */}
            <button
              onClick={() => setIsOpen(!isOpen)}
              className="md:hidden p-2 rounded-lg text-gray-400 hover:text-white hover:bg-white/10 transition-colors"
            >
              {isOpen ? <X className="h-5 w-5" /> : <Menu className="h-5 w-5" />}
            </button>
          </div>
        </div>
      </div>

      {/* Mobile Navigation */}
      {isOpen && (
        <div className="md:hidden border-t border-white/10 bg-slate-950/98 backdrop-blur-xl">
          <div className="px-4 py-3 space-y-1">
            {navigation.map((item) => {
              const Icon = item.icon;
              const active = isActive(item.href);
              return (
                <Link
                  key={item.name}
                  to={item.href}
                  className={`flex items-center space-x-3 px-3 py-2.5 rounded-lg text-sm font-medium transition-all ${
                    active
                      ? 'bg-sky-600/20 text-white border border-sky-500/30'
                      : 'text-gray-400 hover:text-white hover:bg-white/5'
                  }`}
                  onClick={() => setIsOpen(false)}
                >
                  <Icon className={`h-4 w-4 ${active ? 'text-sky-400' : ''}`} />
                  <span>{item.name}</span>
                </Link>
              );
            })}
            <div className={`flex items-center space-x-2 px-3 py-2 rounded-lg text-xs ${
              backendOnline ? 'text-emerald-400' : 'text-red-400'
            }`}>
              <div className={`w-2 h-2 rounded-full ${backendOnline ? 'bg-emerald-400' : 'bg-red-500'}`}></div>
              <span>Backend {backendOnline ? 'Online' : 'Offline'}</span>
            </div>
          </div>
        </div>
      )}
    </nav>
  );
};

export default Navbar;
