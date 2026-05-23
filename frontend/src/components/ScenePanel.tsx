'use client'

import { motion, AnimatePresence } from 'framer-motion'
import { useState, useEffect, useRef } from 'react'

interface ScenePanelProps {
  narration: string
  location: string
  time: string
  weather?: string
  crowdBehavior?: string
  isStreaming?: boolean
}

export default function ScenePanel({
  narration,
  location,
  time,
  weather,
  crowdBehavior,
  isStreaming = false
}: ScenePanelProps) {
  const cleanNarration = narration.replace(/[^a-zA-Z0-9 ]/g, '').substring(0, 150);
  const cleanLocation = location.replace(/[^a-zA-Z0-9 ]/g, '');
  const promptText = `Dramatic comic book panel illustration of ${cleanLocation} ${cleanNarration} cinematic lighting highly detailed historical art style`;
  
  // Free open API endpoint that does not require an API key
  const primaryUrl = `https://image.pollinations.ai/prompt/${encodeURIComponent(promptText)}?width=800&height=400&nologo=true`;
  const fallbackUrl = `https://image.pollinations.ai/prompt/${encodeURIComponent(promptText)}?width=800&height=400&nologo=true&seed=42`;

  const [imgSrc, setImgSrc] = useState(primaryUrl);
  const [hasError, setHasError] = useState(false);
  const [imageFailed, setImageFailed] = useState(false);
  const [enableAI, setEnableAI] = useState(true);
  const isLoadedRef = useRef(false);

  // Load enable/disable preference from localStorage
  useEffect(() => {
    const saved = localStorage.getItem('echoes_enable_ai_images');
    if (saved !== null) {
      setEnableAI(saved === 'true');
    }
  }, []);

  useEffect(() => {
    setImgSrc(primaryUrl);
    setHasError(false);
    setImageFailed(false);
    isLoadedRef.current = false;

    if (!enableAI) return;

    // Timeout if image generation is unresponsive/rate-limited
    const timer = setTimeout(() => {
      if (!isLoadedRef.current) {
        setImgSrc((current) => {
          if (current === primaryUrl) {
            setHasError(true);
            return fallbackUrl;
          } else {
            setImageFailed(true);
          }
          return current;
        });
      }
    }, 8000);

    return () => clearTimeout(timer);
  }, [primaryUrl, fallbackUrl, enableAI]);

  const handleImageLoad = () => {
    isLoadedRef.current = true;
  };

  const handleImageError = () => {
    if (!hasError) {
      setImgSrc(fallbackUrl);
      setHasError(true);
    } else {
      setImageFailed(true);
    }
  };

  const toggleAI = () => {
    const nextVal = !enableAI;
    setEnableAI(nextVal);
    localStorage.setItem('echoes_enable_ai_images', String(nextVal));
  };

  const showPlaceholder = !enableAI || imageFailed;

  return (
    <motion.div
      initial={{ opacity: 0 }}
      animate={{ opacity: 1 }}
      className="card mb-6"
    >
      <div className="flex items-center justify-between mb-4">
        <div className="flex items-center space-x-4">
          <div className="text-royal-gold font-serif text-lg tracking-wide">{location}</div>
          <div className="text-museum-marble/60 text-sm">{time}</div>
        </div>
        <div className="flex items-center space-x-3">
          <button
            onClick={toggleAI}
            type="button"
            className={`text-xs font-serif px-2.5 py-1 rounded border transition-all duration-300 ${
              enableAI
                ? 'bg-royal-gold/15 text-royal-gold border-royal-gold/40 hover:bg-royal-gold/25'
                : 'bg-black/40 text-museum-marble/45 border-museum-marble/20 hover:border-museum-marble/40'
            }`}
          >
            {enableAI ? '🖼️ AI Visuals: ON' : '📜 AI Visuals: OFF'}
          </button>
          {weather && (
            <div className="text-museum-marble/60 text-sm hidden sm:block">
              {weather}
            </div>
          )}
        </div>
      </div>

      {showPlaceholder ? (
        <div className="w-full aspect-[2/1] relative rounded-md overflow-hidden border-2 border-royal-gold/30 bg-gradient-to-br from-royal-indigo/40 via-royal-dark to-royal-indigo/40 flex flex-col items-center justify-center p-6 text-center mb-6 shadow-inner">
          <div className="text-4xl mb-2">📜</div>
          <div className="text-royal-gold font-serif font-bold text-lg text-glow uppercase tracking-wider">{location}</div>
          <div className="text-xs text-museum-marble/60 mt-1 font-serif">Historical Simulation Canvas</div>
        </div>
      ) : (
        <div className="w-full aspect-[2/1] relative rounded-md overflow-hidden border-2 border-royal-gold/30 bg-royal-dark/50 flex items-center justify-center mb-6">
          <div className="absolute inset-0 flex items-center justify-center text-royal-gold/30 font-serif text-sm animate-pulse">Forging Scene Visual...</div>
          <img 
            src={imgSrc} 
            onError={handleImageError}
            onLoad={handleImageLoad}
            alt={`Scene at ${location}`}
            loading="lazy"
            className="relative z-10 w-full h-full object-cover transition-transform hover:scale-105 duration-500"
          />
        </div>
      )}

      <AnimatePresence mode="wait">
        <motion.div
          key={narration}
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          exit={{ opacity: 0, y: -20 }}
          transition={{ duration: 0.5 }}
          className="text-museum-marble/95 leading-relaxed font-serif italic text-lg border-l-4 border-royal-gold/40 pl-4 py-1"
        >
          {narration}
          {isStreaming && (
            <span className="animate-pulse text-royal-gold">|</span>
          )}
        </motion.div>
      </AnimatePresence>

      {crowdBehavior && (
        <motion.div
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          transition={{ delay: 0.3 }}
          className="mt-4 p-3 bg-black/25 rounded border border-royal-gold/10"
        >
          <div className="text-sm text-museum-marble/70">
            <strong className="text-royal-gold font-serif mr-1">Assembly:</strong> {crowdBehavior}
          </div>
        </motion.div>
      )}
    </motion.div>
  )
}