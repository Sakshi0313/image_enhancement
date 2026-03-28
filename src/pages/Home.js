import React, { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import {
  Waves, Image, Shield, Zap, ArrowRight, Brain, Database,
  TrendingUp, CheckCircle, ChevronRight, Activity, Eye, Target
} from 'lucide-react';

const StatCounter = ({ end, suffix = '', duration = 2000 }) => {
  const [count, setCount] = useState(0);
  useEffect(() => {
    let start = 0;
    const step = end / (duration / 16);
    const timer = setInterval(() => {
      start += step;
      if (start >= end) { setCount(end); clearInterval(timer); }
      else setCount(Math.floor(start));
    }, 16);
    return () => clearInterval(timer);
  }, [end, duration]);
  return <span>{count.toLocaleString()}{suffix}</span>;
};

const Home = () => {
  const [activeFeature, setActiveFeature] = useState(0);

  const features = [
    {
      icon: Image,
      title: 'Image Enhancement',
      color: 'sky',
      colorClass: 'text-sky-400',
      bgClass: 'bg-sky-500/10',
      borderClass: 'border-sky-500/30',
      desc: 'Attention U-Net restores color, contrast, and clarity in degraded underwater images with 89% SSIM accuracy.',
      stats: [{ label: 'SSIM Accuracy', value: '89%' }, { label: 'PSNR', value: '24.31 dB' }]
    },
    {
      icon: Shield,
      title: 'Threat Detection',
      color: 'emerald',
      colorClass: 'text-emerald-400',
      bgClass: 'bg-emerald-500/10',
      borderClass: 'border-emerald-500/30',
      desc: 'DeepLabV3+ segments every pixel to identify divers, robots, wrecks and other underwater threats.',
      stats: [{ label: 'Pixel Accuracy', value: '95.3%' }, { label: 'Classes', value: '8' }]
    },
    {
      icon: Brain,
      title: 'Deep Learning',
      color: 'purple',
      colorClass: 'text-purple-400',
      bgClass: 'bg-purple-500/10',
      borderClass: 'border-purple-500/30',
      desc: 'Two custom-trained neural networks working in pipeline for end-to-end underwater scene understanding.',
      stats: [{ label: 'Parameters', value: '31M+' }, { label: 'Training Epochs', value: '52+' }]
    },
  ];

  const pipeline = [
    { step: '01', title: 'Upload Image', desc: 'Upload any underwater image', icon: Image, color: 'sky' },
    { step: '02', title: 'Enhancement', desc: 'Attention U-Net improves quality', icon: Zap, color: 'blue' },
    { step: '03', title: 'Segmentation', desc: 'DeepLabV3+ labels every pixel', icon: Eye, color: 'purple' },
    { step: '04', title: 'Threat Report', desc: 'Threats identified and reported', icon: Target, color: 'emerald' },
  ];

  return (
    <div className="min-h-screen bg-slate-950">

      {/* ── Hero ── */}
      <section className="relative overflow-hidden gradient-hero min-h-screen flex items-center">
        {/* Animated background orbs */}
        <div className="absolute top-1/4 left-1/4 w-96 h-96 bg-sky-500/8 rounded-full blur-3xl animate-pulse"></div>
        <div className="absolute bottom-1/4 right-1/4 w-80 h-80 bg-indigo-500/8 rounded-full blur-3xl animate-pulse" style={{ animationDelay: '1s' }}></div>
        <div className="absolute top-1/2 left-1/2 w-64 h-64 bg-cyan-500/5 rounded-full blur-3xl animate-pulse" style={{ animationDelay: '2s' }}></div>

        <div className="relative max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-24 w-full">
          <div className="text-center">
            {/* Badge */}
            <div className="inline-flex items-center space-x-2 px-4 py-2 rounded-full bg-sky-500/10 border border-sky-500/30 text-sky-400 text-sm font-medium mb-8 animate-fade-in-up">
              <Activity className="h-4 w-4" />
              <span>Deep Learning • Computer Vision • Maritime Security</span>
            </div>

            {/* Icon */}
            <div className="flex justify-center mb-8 animate-float">
              <div className="relative">
                <div className="absolute inset-0 bg-sky-500/20 rounded-2xl blur-xl"></div>
                <div className="relative p-5 rounded-2xl bg-sky-500/10 border border-sky-500/30">
                  <Waves className="h-16 w-16 text-sky-400" />
                </div>
              </div>
            </div>

            {/* Title */}
            <h1 className="text-5xl md:text-7xl font-extrabold text-white mb-6 leading-tight animate-fade-in-up" style={{ animationDelay: '0.1s' }}>
              AI-Powered
              <span className="block text-gradient-blue">Underwater Vision</span>
            </h1>

            <p className="text-xl text-slate-400 mb-10 max-w-2xl mx-auto leading-relaxed animate-fade-in-up" style={{ animationDelay: '0.2s' }}>
              Advanced deep learning pipeline combining <span className="text-sky-400 font-semibold">Attention U-Net</span> enhancement
              and <span className="text-emerald-400 font-semibold">DeepLabV3+</span> segmentation for real-time maritime security.
            </p>

            {/* CTA Buttons */}
            <div className="flex flex-col sm:flex-row items-center justify-center gap-4 animate-fade-in-up" style={{ animationDelay: '0.3s' }}>
              <Link
                to="/enhancement"
                className="group inline-flex items-center space-x-2 bg-sky-600 hover:bg-sky-500 text-white font-semibold px-8 py-4 rounded-xl transition-all duration-200 text-lg shadow-lg shadow-sky-500/25 hover:shadow-sky-500/40 hover:-translate-y-0.5"
              >
                <Zap className="h-5 w-5" />
                <span>Try Enhancement</span>
                <ArrowRight className="h-5 w-5 group-hover:translate-x-1 transition-transform" />
              </Link>
              <Link
                to="/analytics"
                className="inline-flex items-center space-x-2 bg-white/5 hover:bg-white/10 text-white font-semibold px-8 py-4 rounded-xl transition-all duration-200 text-lg border border-white/10 hover:border-white/20"
              >
                <TrendingUp className="h-5 w-5" />
                <span>View Results</span>
              </Link>
            </div>

            {/* Quick stats */}
            <div className="mt-16 grid grid-cols-2 md:grid-cols-4 gap-4 max-w-3xl mx-auto animate-fade-in-up" style={{ animationDelay: '0.4s' }}>
              {[
                { label: 'SSIM Accuracy', value: '89', suffix: '%', color: 'text-sky-400' },
                { label: 'Pixel Accuracy', value: '95', suffix: '.3%', color: 'text-emerald-400' },
                { label: 'Training Images', value: '9070', suffix: '+', color: 'text-purple-400' },
                { label: 'Object Classes', value: '8', suffix: '', color: 'text-amber-400' },
              ].map((s, i) => (
                <div key={i} className="glass-effect rounded-xl p-4 text-center">
                  <p className={`text-2xl font-bold ${s.color}`}>
                    <StatCounter end={parseInt(s.value)} suffix={s.suffix} />
                  </p>
                  <p className="text-xs text-slate-500 mt-1">{s.label}</p>
                </div>
              ))}
            </div>
          </div>
        </div>

        {/* Scroll indicator */}
        <div className="absolute bottom-8 left-1/2 -translate-x-1/2 flex flex-col items-center space-y-2 text-slate-600">
          <span className="text-xs">Scroll to explore</span>
          <div className="w-5 h-8 border border-slate-700 rounded-full flex justify-center pt-1.5">
            <div className="w-1 h-2 bg-sky-500 rounded-full animate-bounce"></div>
          </div>
        </div>
      </section>

      {/* ── Features ── */}
      <section className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-24">
        <div className="text-center mb-16">
          <span className="badge-blue mb-4 inline-block">Core Capabilities</span>
          <h2 className="text-4xl font-bold text-white mb-4">What This System Does</h2>
          <p className="text-slate-400 max-w-xl mx-auto">Two specialized deep learning models working together for complete underwater scene understanding.</p>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
          {features.map((f, i) => {
            const Icon = f.icon;
            return (
              <div
                key={i}
                onClick={() => setActiveFeature(i)}
                className={`glass-effect rounded-2xl p-8 cursor-pointer card-hover transition-all duration-300 ${
                  activeFeature === i ? `border-${f.color}-500/40 shadow-lg` : ''
                }`}
              >
                <div className={`inline-flex p-3 rounded-xl ${f.bgClass} border ${f.borderClass} mb-5`}>
                  <Icon className={`h-7 w-7 ${f.colorClass}`} />
                </div>
                <h3 className="text-xl font-bold text-white mb-3">{f.title}</h3>
                <p className="text-slate-400 text-sm leading-relaxed mb-5">{f.desc}</p>
                <div className="grid grid-cols-2 gap-3">
                  {f.stats.map((s, j) => (
                    <div key={j} className="bg-slate-800/50 rounded-lg p-3 text-center">
                      <p className={`text-lg font-bold ${f.colorClass}`}>{s.value}</p>
                      <p className="text-xs text-slate-500">{s.label}</p>
                    </div>
                  ))}
                </div>
              </div>
            );
          })}
        </div>
      </section>

      {/* ── Pipeline ── */}
      <section className="bg-slate-900/50 border-y border-white/5 py-24">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="text-center mb-16">
            <span className="badge-purple mb-4 inline-block">How It Works</span>
            <h2 className="text-4xl font-bold text-white mb-4">Processing Pipeline</h2>
            <p className="text-slate-400">From raw underwater image to actionable security intelligence in seconds.</p>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-4 gap-6 relative">
            {/* Connector line */}
            <div className="hidden md:block absolute top-12 left-[12.5%] right-[12.5%] h-px bg-gradient-to-r from-sky-500/50 via-purple-500/50 to-emerald-500/50"></div>

            {pipeline.map((step, i) => {
              const Icon = step.icon;
              const colors = {
                sky: { bg: 'bg-sky-500/10', border: 'border-sky-500/30', text: 'text-sky-400', num: 'text-sky-500' },
                blue: { bg: 'bg-blue-500/10', border: 'border-blue-500/30', text: 'text-blue-400', num: 'text-blue-500' },
                purple: { bg: 'bg-purple-500/10', border: 'border-purple-500/30', text: 'text-purple-400', num: 'text-purple-500' },
                emerald: { bg: 'bg-emerald-500/10', border: 'border-emerald-500/30', text: 'text-emerald-400', num: 'text-emerald-500' },
              }[step.color];
              return (
                <div key={i} className="flex flex-col items-center text-center relative">
                  <div className={`relative z-10 p-4 rounded-2xl ${colors.bg} border ${colors.border} mb-4`}>
                    <Icon className={`h-8 w-8 ${colors.text}`} />
                  </div>
                  <span className={`text-xs font-bold ${colors.num} mb-1`}>{step.step}</span>
                  <h4 className="text-white font-semibold mb-1">{step.title}</h4>
                  <p className="text-slate-500 text-sm">{step.desc}</p>
                  {i < pipeline.length - 1 && (
                    <ChevronRight className="md:hidden h-5 w-5 text-slate-600 mt-3" />
                  )}
                </div>
              );
            })}
          </div>
        </div>
      </section>

      {/* ── Technical Details ── */}
      <section className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-24">
        <div className="text-center mb-16">
          <span className="badge-green mb-4 inline-block">Technical Approach</span>
          <h2 className="text-4xl font-bold text-white mb-4">Model Architecture</h2>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
          {/* Enhancement */}
          <div className="glass-effect rounded-2xl p-8 gradient-card-blue">
            <div className="flex items-center space-x-3 mb-6">
              <div className="p-2.5 rounded-xl bg-sky-500/10 border border-sky-500/30">
                <Zap className="h-6 w-6 text-sky-400" />
              </div>
              <div>
                <h3 className="text-xl font-bold text-white">Attention U-Net</h3>
                <span className="badge-blue">Enhancement Model</span>
              </div>
            </div>
            <div className="space-y-3">
              {[
                'Encoder-decoder with attention gates on skip connections',
                'Hybrid loss: L1 (50%) + SSIM (50%) with denormalization fix',
                'Trained on EUVP dataset — 8,003 paired image samples',
                '31M parameters • Adam optimizer • LR 0.0002',
                'Final: SSIM 89.0% • PSNR 24.31 dB • Epoch 52',
              ].map((item, i) => (
                <div key={i} className="flex items-start space-x-3">
                  <CheckCircle className="h-4 w-4 text-sky-400 mt-0.5 flex-shrink-0" />
                  <span className="text-slate-300 text-sm">{item}</span>
                </div>
              ))}
            </div>
            <div className="mt-6">
              <div className="flex justify-between text-xs text-slate-500 mb-1.5">
                <span>SSIM Score</span><span className="text-sky-400 font-medium">89.0%</span>
              </div>
              <div className="metric-bar">
                <div className="metric-fill bg-gradient-to-r from-sky-600 to-blue-500" style={{ width: '89%' }}></div>
              </div>
            </div>
          </div>

          {/* Segmentation */}
          <div className="glass-effect rounded-2xl p-8 gradient-card-green">
            <div className="flex items-center space-x-3 mb-6">
              <div className="p-2.5 rounded-xl bg-emerald-500/10 border border-emerald-500/30">
                <Shield className="h-6 w-6 text-emerald-400" />
              </div>
              <div>
                <h3 className="text-xl font-bold text-white">DeepLabV3+</h3>
                <span className="badge-green">Segmentation Model</span>
              </div>
            </div>
            <div className="space-y-3">
              {[
                'ResNet50 encoder pretrained on ImageNet',
                'Combined loss: CE (50%) + Dice (50%) for class balance',
                'Trained on SUIM dataset — 1,067 underwater images',
                '8 semantic classes including divers, robots, wrecks',
                'Final: Pixel Accuracy 95.3% • IoU 64.9% • Epoch 28',
              ].map((item, i) => (
                <div key={i} className="flex items-start space-x-3">
                  <CheckCircle className="h-4 w-4 text-emerald-400 mt-0.5 flex-shrink-0" />
                  <span className="text-slate-300 text-sm">{item}</span>
                </div>
              ))}
            </div>
            <div className="mt-6">
              <div className="flex justify-between text-xs text-slate-500 mb-1.5">
                <span>Pixel Accuracy</span><span className="text-emerald-400 font-medium">95.3%</span>
              </div>
              <div className="metric-bar">
                <div className="metric-fill bg-gradient-to-r from-emerald-600 to-teal-500" style={{ width: '95.3%' }}></div>
              </div>
            </div>
          </div>
        </div>

        {/* Dataset info */}
        <div className="mt-8 grid grid-cols-1 md:grid-cols-2 gap-6">
          {[
            {
              icon: Database, title: 'EUVP Dataset', color: 'sky',
              items: ['8,003 training pairs', '1,714 validation pairs', 'Paired degraded/enhanced images', 'Multiple underwater conditions']
            },
            {
              icon: Database, title: 'SUIM Dataset', color: 'emerald',
              items: ['1,067 training images', '228 validation images', '8 semantic classes annotated', 'Pixel-level segmentation masks']
            },
          ].map((d, i) => {
            const Icon = d.icon;
            const c = d.color === 'sky' ? { text: 'text-sky-400', bg: 'bg-sky-500/10', border: 'border-sky-500/30' }
                                        : { text: 'text-emerald-400', bg: 'bg-emerald-500/10', border: 'border-emerald-500/30' };
            return (
              <div key={i} className="glass-effect rounded-xl p-6">
                <div className="flex items-center space-x-3 mb-4">
                  <div className={`p-2 rounded-lg ${c.bg} border ${c.border}`}>
                    <Icon className={`h-5 w-5 ${c.text}`} />
                  </div>
                  <h4 className="text-white font-semibold">{d.title}</h4>
                </div>
                <div className="grid grid-cols-2 gap-2">
                  {d.items.map((item, j) => (
                    <div key={j} className="flex items-center space-x-2 text-sm text-slate-400">
                      <div className={`w-1.5 h-1.5 rounded-full ${c.text.replace('text-', 'bg-')}`}></div>
                      <span>{item}</span>
                    </div>
                  ))}
                </div>
              </div>
            );
          })}
        </div>
      </section>

      {/* ── CTA ── */}
      <section className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-16 pb-24">
        <div className="relative overflow-hidden rounded-3xl gradient-ocean p-12 text-center">
          <div className="absolute inset-0 opacity-20">
            <div className="absolute top-0 left-1/4 w-64 h-64 bg-white/10 rounded-full blur-3xl"></div>
            <div className="absolute bottom-0 right-1/4 w-48 h-48 bg-white/10 rounded-full blur-3xl"></div>
          </div>
          <div className="relative z-10">
            <Waves className="h-12 w-12 text-white/80 mx-auto mb-4 animate-float" />
            <h2 className="text-4xl font-bold text-white mb-4">Ready to Explore?</h2>
            <p className="text-sky-100 text-lg mb-8 max-w-xl mx-auto">
              Upload an underwater image and watch both AI models work together in real-time.
            </p>
            <div className="flex flex-col sm:flex-row items-center justify-center gap-4">
              <Link
                to="/enhancement"
                className="group inline-flex items-center space-x-2 bg-white text-sky-700 hover:bg-sky-50 font-bold px-8 py-4 rounded-xl transition-all duration-200 text-lg shadow-xl hover:-translate-y-0.5"
              >
                <span>Start Analysis</span>
                <ArrowRight className="h-5 w-5 group-hover:translate-x-1 transition-transform" />
              </Link>
              <Link
                to="/analytics"
                className="inline-flex items-center space-x-2 bg-white/10 hover:bg-white/20 text-white font-semibold px-8 py-4 rounded-xl transition-all duration-200 text-lg border border-white/20"
              >
                <TrendingUp className="h-5 w-5" />
                <span>View Analytics</span>
              </Link>
            </div>
          </div>
        </div>
      </section>
    </div>
  );
};

export default Home;
