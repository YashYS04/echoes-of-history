'use client'

import { FormEvent, useState, useEffect, useRef } from 'react'
import { motion, AnimatePresence } from 'framer-motion'
import { apiClient, DebateTurn } from '@/lib/api'
import Link from 'next/link'

interface Character {
  id: string
  name: string
  biography: string
}

const DEBATE_WORLDS = [
  { id: 'roman-senate-44bce', name: 'Roman Senate (44 BCE)', defaultTopic: 'Should Caesar accept permanent dictatorship?' },
  { id: 'mughal-court-akbar', name: 'Mughal Court (Akbar Era)', defaultTopic: 'Should the empire implement the universal peace policy of Sulh-i-Kul?' },
  { id: 'shivaji-maharaj-court', name: "Shivaji Maharaj's Court", defaultTopic: 'Is it strategic to sign the Treaty of Purandar with the Mughal envoy?' },
  { id: 'nalanda-university', name: 'Ancient Nalanda University', defaultTopic: 'Should Yogacara consciousness-only philosophy be taught as the ultimate truth?' },
  { id: 'renaissance-florence', name: 'Renaissance Florence', defaultTopic: 'Should the Medici bank spend reserves on public art instead of foreign mercenaries?' },
  { id: 'ancient-egypt', name: 'Ancient Egypt', defaultTopic: 'Should the traditional gods of Amun be restored over Akhenaten\'s Atenism?' },
  { id: 'french-revolution', name: 'French Revolution', defaultTopic: 'Is revolutionary terror justified to safeguard the Republic of Virtue?' }
]

// Subcomponent for handling image fallback robustly
function DebateImage({ speakerName, topic, enableAI }: { speakerName: string; topic: string; enableAI: boolean }) {
  const cleanTopic = topic.replace(/[^a-zA-Z0-9 ]/g, '')
  const cleanSpeaker = speakerName.replace(/[^a-zA-Z0-9 ]/g, '')
  const promptText = `Dramatic comic book panel illustration of ${cleanSpeaker} debating about ${cleanTopic} cinematic lighting highly detailed historical art style`
  
  // Free open API endpoint that does not require an API key
  const primaryUrl = `https://image.pollinations.ai/prompt/${encodeURIComponent(promptText)}?width=512&height=512&nologo=true`
  const fallbackUrl = `https://image.pollinations.ai/prompt/${encodeURIComponent(promptText)}?width=512&height=512&nologo=true&seed=42`
  
  const [imgSrc, setImgSrc] = useState(primaryUrl)
  const [hasError, setHasError] = useState(false)
  const [imageFailed, setImageFailed] = useState(false)
  const isLoadedRef = useRef(false)

  useEffect(() => {
    setImgSrc(primaryUrl)
    setHasError(false)
    setImageFailed(false)
    isLoadedRef.current = false

    if (!enableAI) return

    // Timeout if image generation hangs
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
  }, [primaryUrl, fallbackUrl, enableAI])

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

  const showPlaceholder = !enableAI || imageFailed

  if (showPlaceholder) {
    return (
      <div className="aspect-square relative rounded-md overflow-hidden border-2 border-royal-gold/30 bg-gradient-to-br from-royal-indigo/40 via-royal-dark to-royal-indigo/40 flex flex-col items-center justify-center p-4 text-center">
        <div className="text-4xl mb-2">🎭</div>
        <div className="text-royal-gold font-serif font-bold text-sm uppercase tracking-wider">{speakerName}</div>
        <div className="text-[10px] text-museum-marble/55 mt-1 font-serif">Debater Silhouette</div>
      </div>
    )
  }

  return (
    <div className="aspect-square relative rounded-md overflow-hidden border-2 border-royal-gold/30 bg-royal-dark/50 flex items-center justify-center">
      <div className="absolute inset-0 flex items-center justify-center text-royal-gold/30 font-serif text-sm animate-pulse">Orchestrating Visual...</div>
      <img 
        src={imgSrc} 
        alt={`${speakerName} debating`}
        onError={handleImageError}
        onLoad={handleImageLoad}
        loading="lazy"
        className="relative z-10 w-full h-full object-cover transition-transform hover:scale-105 duration-500"
      />
    </div>
  )
}

export default function DebatePage() {
  const [selectedWorldId, setSelectedWorldId] = useState('roman-senate-44bce')
  const [topic, setTopic] = useState('Should Caesar accept permanent dictatorship?')
  const [characters, setCharacters] = useState<Character[]>([])
  const [customNames, setCustomNames] = useState<Record<string, string>>({})
  const [transcript, setTranscript] = useState<DebateTurn[]>([])
  const [loading, setLoading] = useState(false)
  const [enableAIImages, setEnableAIImages] = useState(true)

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

  // Fetch character templates when selectedWorldId changes
  useEffect(() => {
    const loadCharacters = async () => {
      try {
        const list = await apiClient.getCharacters(selectedWorldId)
        setCharacters(list)
        // Reset custom names dictionary
        const namesDict: Record<string, string> = {}
        list.forEach((c: any) => {
          namesDict[c.id] = c.name
        })
        setCustomNames(namesDict)
      } catch (err) {
        console.error('Failed to load world characters for debate:', err)
      }
    }
    loadCharacters()

    // Update default topic
    const worldObj = DEBATE_WORLDS.find(w => w.id === selectedWorldId)
    if (worldObj) {
      setTopic(worldObj.defaultTopic)
    }
  }, [selectedWorldId])

  const runDebate = async (event: FormEvent) => {
    event.preventDefault()
    setLoading(true)
    setTranscript([]) // Clear prior rounds
    try {
      const result = await apiClient.runDebate(topic, 3, selectedWorldId, customNames)
      setTranscript(result.transcript)
    } catch (err) {
      console.error('Failed to run debate:', err)
    } finally {
      setLoading(false)
    }
  }

  const handleNameChange = (charId: string, newName: string) => {
    setCustomNames(prev => ({
      ...prev,
      [charId]: newName
    }))
  }

  return (
    <main className="min-h-screen bg-royal-dark px-4 py-10 relative overflow-hidden">
      {/* Royal decorative glows */}
      <div className="absolute inset-0 bg-[radial-gradient(circle_at_50%_-10%,rgba(122,27,36,0.12),transparent_60%)] pointer-events-none" />

      <div className="mx-auto max-w-5xl relative z-10">
        <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4 mb-8">
          <div className="flex items-center gap-4">
            <Link href="/">
              <button className="text-xs font-serif uppercase border border-royal-gold/30 hover:border-royal-gold text-royal-gold px-3 py-1.5 rounded transition-all">
                &larr; Main Menu
              </button>
            </Link>
            <h1 className="font-serif text-4xl text-royal-gold tracking-wide text-glow font-bold">
              Debate Arena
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
            {enableAIImages ? '🖼️ AI Visuals: ON' : '🎭 AI Visuals: OFF'}
          </button>
        </div>

        <div className="grid lg:grid-cols-3 gap-8">
          {/* Debate Parameters Form */}
          <form onSubmit={runDebate} className="card lg:col-span-2 space-y-6 bg-black/45 border-royal-gold/25 shadow-2xl">
            <h2 className="text-xl font-serif text-royal-gold font-bold tracking-wide border-b border-royal-gold/15 pb-2">Debate Parameters</h2>
            
            {/* World Selector */}
            <div className="flex flex-col gap-2">
              <label className="text-xs font-serif font-bold uppercase tracking-wider text-royal-gold/80" htmlFor="world-select">Historical Context</label>
              <select
                id="world-select"
                value={selectedWorldId}
                onChange={(e) => setSelectedWorldId(e.target.value)}
                className="w-full rounded border border-royal-gold/20 bg-royal-dark/80 text-museum-marble px-4 py-3 outline-none focus:border-royal-gold transition-all"
              >
                {DEBATE_WORLDS.map((w) => (
                  <option key={w.id} value={w.id} className="bg-royal-dark text-museum-marble">
                    {w.name}
                  </option>
                ))}
              </select>
            </div>

            {/* Topic Input */}
            <div className="flex flex-col gap-2">
              <label className="text-xs font-serif font-bold uppercase tracking-wider text-royal-gold/80" htmlFor="debate-topic-input">Debate Topic</label>
              <textarea
                id="debate-topic-input"
                rows={2}
                value={topic}
                onChange={(event) => setTopic(event.target.value)}
                className="w-full rounded border border-royal-gold/20 bg-royal-dark/80 text-museum-marble px-4 py-3 outline-none focus:border-royal-gold transition-all"
                placeholder="Enter the core issue for debate..."
              />
            </div>

            {/* Run Button */}
            <button className="btn-primary w-full py-4 text-base font-bold tracking-wider" disabled={loading}>
              {loading ? 'Orchestrating Historical Discourse...' : 'Convene 3-Round Debate'}
            </button>
          </form>

          {/* Speakers List and Customizer */}
          <div className="card bg-black/45 border-royal-gold/20 h-fit">
            <h2 className="text-xl font-serif text-royal-gold font-bold tracking-wide border-b border-royal-gold/15 pb-2 mb-4">Debaters Names</h2>
            {characters.length === 0 ? (
              <p className="text-sm text-museum-marble/40 italic">Loading speakers...</p>
            ) : (
              <div className="space-y-4">
                {characters.map((char) => (
                  <div key={char.id} className="flex flex-col gap-1.5 p-3.5 rounded bg-royal-dark/45 border border-royal-gold/10">
                    <label className="text-[10px] font-mono uppercase tracking-[0.2em] text-royal-gold/60">
                      ID: {char.id}
                    </label>
                    <input
                      type="text"
                      value={customNames[char.id] || ''}
                      onChange={(e) => handleNameChange(char.id, e.target.value)}
                      className="w-full rounded border border-royal-gold/25 bg-black/40 px-3 py-2 text-sm text-museum-marble font-serif focus:border-royal-gold outline-none focus:ring-1 focus:ring-royal-gold/30"
                      placeholder={char.name}
                    />
                    <span className="text-[10px] text-museum-marble/55 italic line-clamp-1">{char.biography}</span>
                  </div>
                ))}
              </div>
            )}
          </div>
        </div>

        {/* Debate Transcript */}
        <section className="mt-12 space-y-8">
          <AnimatePresence>
            {transcript.map((turn, index) => (
              <motion.article
                key={`${turn.round}-${turn.speaker}-${index}`}
                initial={{ opacity: 0, y: 30 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ delay: index * 0.12 }}
                className="card overflow-hidden bg-royal-indigo/15 border-royal-gold/30 shadow-2xl relative"
              >
                {/* Visual Accent */}
                <div className="absolute top-0 left-0 w-1.5 h-full bg-gradient-to-b from-royal-gold to-royal-crimson" />
                
                <div className="flex flex-col md:flex-row gap-6 pl-2">
                  <div className="w-full md:w-1/3 shrink-0">
                    <DebateImage speakerName={turn.speaker_name} topic={topic} enableAI={enableAIImages} />
                  </div>
                  <div className="flex-1 flex flex-col justify-center">
                    <div className="mb-4 flex items-center justify-between gap-4 border-b border-royal-gold/15 pb-2">
                      <h2 className="font-serif text-2xl text-royal-gold font-bold tracking-wide text-glow">{turn.speaker_name}</h2>
                      <span className="text-[10px] font-serif font-bold uppercase tracking-[0.2em] text-royal-gold bg-royal-gold/10 border border-royal-gold/30 px-3 py-1 rounded">
                        Round {turn.round}
                      </span>
                    </div>
                    <p className="leading-relaxed text-museum-marble/95 text-lg italic border-l-4 border-royal-crimson/50 pl-4 py-2 bg-black/10 rounded-r font-serif">
                      &quot;{turn.content}&quot;
                    </p>
                  </div>
                </div>
              </motion.article>
            ))}
          </AnimatePresence>
        </section>
      </div>
    </main>
  )
}
