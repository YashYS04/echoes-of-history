'use client'

import { FormEvent, useState, useEffect, useRef } from 'react'
import { motion } from 'framer-motion'
import { apiClient } from '@/lib/api'
import Link from 'next/link'

export default function AlternateHistoryLabPage() {
  const [premise, setPremise] = useState('What if Caesar survived the Ides of March?')
  const [projection, setProjection] = useState<any>(null)
  const [loading, setLoading] = useState(false)

  // Image loading fallbacks
  const [imgSrc, setImgSrc] = useState('')
  const [hasError, setHasError] = useState(false)
  const [imageFailed, setImageFailed] = useState(false)
  const [enableAIImages, setEnableAIImages] = useState(true)
  const isLoadedRef = useRef(false)

  // Load enable/disable preference from localStorage
  useEffect(() => {
    const saved = localStorage.getItem('echoes_enable_ai_images')
    if (saved !== null) {
      setEnableAIImages(saved === 'true')
    }
  }, [])

  const toggleAI = () => {
    const nextVal = !enableAIImages;
    setEnableAIImages(nextVal);
    localStorage.setItem('echoes_enable_ai_images', String(nextVal));
  };

  const cleanPremise = premise.replace(/[^a-zA-Z0-9 ]/g, '')
  const promptText = `Cinematic historical illustration of alternate history scenario ${cleanPremise} dramatic lighting highly detailed concept art`
  
  // Free open API endpoint that does not require an API key
  const primaryUrl = `https://image.pollinations.ai/prompt/${encodeURIComponent(promptText)}?width=1024&height=512&nologo=true`
  const fallbackUrl = `https://image.pollinations.ai/prompt/${encodeURIComponent(promptText)}?width=1024&height=512&nologo=true&seed=100`

  useEffect(() => {
    if (projection) {
      setImgSrc(primaryUrl)
      setHasError(false)
      setImageFailed(false)
      isLoadedRef.current = false

      if (!enableAIImages) return

      // Timeout if image generation is unresponsive
      const timer = setTimeout(() => {
        if (!isLoadedRef.current) {
          setImgSrc((current) => {
            if (current === primaryUrl) {
              setHasError(true)
              return fallbackUrl
            } else {
              setImageFailed(true)
            }
            return current
          })
        }
      }, 8000)

      return () => clearTimeout(timer)
    }
  }, [projection, primaryUrl, fallbackUrl, enableAIImages])

  const handleImageLoad = () => {
    isLoadedRef.current = true
  }

  const handleImageError = () => {
    if (!hasError) {
      setImgSrc(fallbackUrl)
      setHasError(true)
    } else {
      setImageFailed(true)
    }
  }

  const runProjection = async (event: FormEvent) => {
    event.preventDefault()
    setLoading(true)
    setProjection(null)
    setImageFailed(false)
    setHasError(false)
    try {
      setProjection(await apiClient.projectAlternateHistory(premise, 8))
    } catch (err) {
      console.error('Failed to run timeline projection:', err)
    } finally {
      setLoading(false)
    }
  }

  const sections = projection ? [
    ['Assumptions', projection.assumptions || []],
    ['Key Divergences', projection.divergences || []],
    ['Stabilising Forces', projection.stabilising_forces || []],
    ['Plausible End States', projection.plausible_end_states || []],
    ['Uncertainty Notes', projection.uncertainty_notes || []]
  ] : []

  return (
    <main className="min-h-screen bg-royal-dark px-4 py-10 relative overflow-hidden">
      {/* Background aesthetics */}
      <div className="absolute inset-0 bg-[radial-gradient(circle_at_50%_-10%,rgba(122,27,36,0.12),transparent_60%)] pointer-events-none" />

      <div className="mx-auto max-w-6xl relative z-10">
        <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4 mb-8">
          <div className="flex items-center gap-4">
            <Link href="/">
              <button className="text-xs font-serif uppercase border border-royal-gold/30 hover:border-royal-gold text-royal-gold px-3 py-1.5 rounded transition-all">
                &larr; Main Menu
              </button>
            </Link>
            <h1 className="font-serif text-4xl text-royal-gold tracking-wide text-glow font-bold">
              Alternate History Lab
            </h1>
          </div>
          <button
            onClick={toggleAI}
            type="button"
            className={`text-xs font-serif px-3 py-1.5 rounded border transition-all duration-300 ${
              enableAIImages
                ? 'bg-royal-gold/15 text-royal-gold border-royal-gold/40 hover:bg-royal-gold/25'
                : 'bg-black/40 text-museum-marble/45 border-museum-marble/20 hover:border-museum-marble/40'
            }`}
          >
            {enableAIImages ? '🖼️ AI Visuals: ON' : '🧪 AI Visuals: OFF'}
          </button>
        </div>

        <form onSubmit={runProjection} className="card bg-black/45 border-royal-gold/25 space-y-4">
          <label className="text-xs font-serif font-bold uppercase tracking-wider text-royal-gold/80" htmlFor="premise">What if...</label>
          <textarea
            id="premise"
            value={premise}
            onChange={(event) => setPremise(event.target.value)}
            className="w-full min-h-24 rounded border border-royal-gold/20 bg-royal-dark/80 text-museum-marble px-4 py-3 outline-none focus:border-royal-gold transition-all"
            placeholder="Type your alternate historical premise..."
          />
          <button className="btn-primary" disabled={loading}>
            {loading ? 'Forging Alternate Chronicle...' : 'Run Projection'}
          </button>
        </form>

        {projection && (
          <motion.div 
            initial={{ opacity: 0, y: 30 }}
            animate={{ opacity: 1, y: 0 }}
            className="mt-12 space-y-8"
          >
            {/* Gilded Timeline Visual / Parchment Fallback */}
            {(!enableAIImages || imageFailed) ? (
              <div className="relative w-full h-80 md:h-[400px] border-2 border-royal-gold/40 rounded-xl bg-gradient-to-br from-royal-indigo/40 via-royal-dark to-royal-indigo/40 flex flex-col items-center justify-center p-8 text-center shadow-[0_0_25px_rgba(223,178,71,0.1)]">
                <div className="text-5xl mb-3">🧪</div>
                <h2 className="text-2xl md:text-3xl font-serif text-royal-gold text-glow font-bold uppercase tracking-wider mb-2">
                  Hypothetical Baseline Forged
                </h2>
                <p className="text-museum-marble/70 max-w-xl text-sm italic font-serif leading-relaxed">&quot;{premise}&quot;</p>
              </div>
            ) : (
              <div className="card overflow-hidden p-0 border-2 border-royal-gold/40 rounded-xl relative shadow-lg">
                <div className="relative w-full h-80 md:h-[400px] bg-royal-dark flex items-center justify-center">
                  <div className="absolute inset-0 flex items-center justify-center text-royal-gold/30 font-serif text-lg animate-pulse">Forging Timeline Visual...</div>
                  <img 
                    src={imgSrc}
                    onError={handleImageError}
                    onLoad={handleImageLoad}
                    alt={`Alternate History: ${premise}`}
                    loading="lazy"
                    className="relative z-10 w-full h-full object-cover"
                  />
                  <div className="absolute inset-0 z-20 bg-gradient-to-t from-royal-dark via-royal-dark/30 to-transparent flex flex-col justify-end p-8">
                    <h2 className="text-3xl md:text-4xl font-serif text-royal-gold font-bold drop-shadow-lg text-glow">
                      A New Timeline Forged
                    </h2>
                  </div>
                </div>
              </div>
            )}

            {/* Analysis Sections */}
            <div className="grid gap-6 md:grid-cols-2">
              {sections.map(([title, items]) => (
                <section key={title as string} className="card bg-black/45 border-royal-gold/20 hover:border-royal-gold/40 transition-colors">
                  <h2 className="mb-4 font-serif text-2xl text-royal-gold font-bold tracking-wide border-b border-royal-gold/15 pb-2">{title as string}</h2>
                  <ul className="space-y-3 text-sm text-museum-marble/95">
                    {(items as string[]).map((item, i) => (
                      <li key={i} className="flex gap-3">
                        <span className="text-royal-gold font-bold">✦</span>
                        <span className="leading-relaxed">{item}</span>
                      </li>
                    ))}
                  </ul>
                </section>
              ))}
            </div>
          </motion.div>
        )}
      </div>
    </main>
  )
}
