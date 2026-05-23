'use client'

import { useEffect, useState } from 'react'
import { motion } from 'framer-motion'
import Link from 'next/link'
import { apiClient, World } from '@/lib/api'

export default function WorldsPage() {
  const [worlds, setWorlds] = useState<World[]>([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const fetchWorlds = async () => {
      try {
        setWorlds(await apiClient.getWorlds())
      } catch (error) {
        console.error('Failed to fetch worlds:', error)
      } finally {
        setLoading(false)
      }
    }

    fetchWorlds()
  }, [])

  if (loading) {
    return (
      <div className="min-h-screen bg-royal-dark flex items-center justify-center relative">
        <div className="absolute inset-0 bg-[radial-gradient(circle_at_50%_50%,rgba(122,27,36,0.12),transparent_70%)] pointer-events-none" />
        <div className="text-royal-gold text-2xl font-serif animate-pulse text-glow tracking-widest uppercase">Loading Chronicles...</div>
      </div>
    )
  }

  return (
    <div className="min-h-screen bg-royal-dark py-20 px-4 relative overflow-hidden">
      {/* Royal decorative glows */}
      <div className="absolute inset-0 bg-[radial-gradient(circle_at_50%_-10%,rgba(122,27,36,0.15),transparent_60%)] pointer-events-none" />
      <div className="absolute inset-0 opacity-10 [background-image:linear-gradient(rgba(223,178,71,0.03)_1px,transparent_1px),linear-gradient(90deg,rgba(223,178,71,0.03)_1px,transparent_1px)] [background-size:48px_48px] pointer-events-none" />

      <div className="max-w-6xl mx-auto relative z-10">
        <div className="flex flex-col items-center mb-16">
          <Link href="/">
            <button className="text-xs font-serif uppercase border border-royal-gold/30 hover:border-royal-gold text-royal-gold px-4 py-2 rounded transition-all mb-6">
              &larr; Return to Citadel
            </button>
          </Link>
          <motion.h1
            initial={{ opacity: 0, y: 30 }}
            animate={{ opacity: 1, y: 0 }}
            className="text-4xl md:text-6xl font-serif text-center text-royal-gold tracking-wide text-glow font-bold"
          >
            Select Your Chronicle
          </motion.h1>
          <div className="h-0.5 w-32 bg-gradient-to-r from-transparent via-royal-gold/50 to-transparent mt-4" />
        </div>

        <div className="grid md:grid-cols-2 gap-8">
          {worlds.map((world, index) => (
            <motion.div
              key={world.id}
              initial={{ opacity: 0, y: 40 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: index * 0.12 }}
              className="card group hover:translate-y-[-4px]"
            >
              <div className="mb-6">
                <div className="flex justify-between items-start gap-4 mb-2">
                  <h2 className="text-2xl font-serif text-royal-gold font-bold group-hover:text-glow transition-all">
                    {world.name}
                  </h2>
                  <span className="text-[10px] font-serif uppercase tracking-wider text-royal-gold/60 border border-royal-gold/20 px-2 py-0.5 rounded bg-black/20">
                    {world.era}
                  </span>
                </div>
                <div className="gold-divider my-3" />
                <p className="text-museum-marble/85 leading-relaxed text-sm md:text-base">{world.description}</p>
              </div>

              <div className="flex justify-between items-center mt-8">
                <div className="text-xs font-mono text-museum-marble/40 uppercase tracking-widest">
                  Ready to simulate
                </div>
                <Link href={`/simulation/${world.id}`}>
                  <button className="btn-primary py-2.5 px-6 text-sm">
                    Enter Chronicle
                  </button>
                </Link>
              </div>
            </motion.div>
          ))}
        </div>

      </div>
    </div>
  )
}
