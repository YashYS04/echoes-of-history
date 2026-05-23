'use client'

import { useEffect, useState } from 'react'
import { motion } from 'framer-motion'
import Link from 'next/link'
import { apiClient, TimelineBranch } from '@/lib/api'
import TimelineBranchTree from '@/components/exploration/TimelineBranchTree'
import RelationshipGraph from '@/components/exploration/RelationshipGraph'
import EventExplorer from '@/components/exploration/EventExplorer'

export default function TimelinePage() {
  const [branches, setBranches] = useState<TimelineBranch[]>([])

  useEffect(() => {
    apiClient.getTimelineBranches()
      .then(setBranches)
      .catch(() => setBranches([
        {
          id: 'canonical',
          name: 'Canonical Baseline',
          parent_id: null,
          divergence: 'Historical baseline',
          causal_explanation: 'Events follow the commonly attested record until a user intervention creates a branch.',
          created_at: new Date().toISOString(),
          canonical: true
        }
      ]))
  }, [])

  return (
    <main className="min-h-screen bg-royal-dark px-4 py-10 relative overflow-hidden">
      {/* Background decoration */}
      <div className="absolute inset-0 bg-[radial-gradient(circle_at_50%_-10%,rgba(122,27,36,0.12),transparent_60%)] pointer-events-none" />

      <div className="mx-auto max-w-7xl relative z-10">
        <div className="mb-8 flex flex-col sm:flex-row sm:items-center justify-between gap-4 border-b border-royal-gold/15 pb-6">
          <div>
            <div className="flex items-center gap-3 mb-2">
              <Link href="/">
                <button className="text-xs font-serif uppercase border border-royal-gold/30 hover:border-royal-gold text-royal-gold px-2.5 py-1 rounded transition-all">
                  &larr; Exit
                </button>
              </Link>
            </div>
            <motion.h1 
              initial={{ opacity: 0, y: 15 }} 
              animate={{ opacity: 1, y: 0 }} 
              className="font-serif text-4xl text-royal-gold font-bold tracking-wide text-glow"
            >
              Timeline Explorer
            </motion.h1>
            <p className="mt-2 max-w-2xl text-sm text-museum-marble/70 leading-relaxed">
              Explore the canonical historic baselines or navigate simulated branches resulting from your actions.
            </p>
          </div>
          <Link href="/worlds">
            <button className="btn-primary py-2.5 px-6 text-sm">
              Enter Chronicle
            </button>
          </Link>
        </div>

        <div className="grid gap-6 lg:grid-cols-[1.2fr_0.8fr]">
          <section>
            <TimelineBranchTree branches={branches} />
          </section>
          <aside className="space-y-6">
            <div className="card bg-black/45 border-royal-gold/20">
              <h2 className="mb-4 font-serif text-xl text-royal-gold font-bold tracking-wide border-b border-royal-gold/10 pb-1.5">Relationship Graph</h2>
              <RelationshipGraph />
            </div>
            <div className="card bg-black/45 border-royal-gold/20">
              <h2 className="mb-4 font-serif text-xl text-royal-gold font-bold tracking-wide border-b border-royal-gold/10 pb-1.5">Event Explorer</h2>
              <EventExplorer />
            </div>
          </aside>
        </div>
      </div>
    </main>
  )
}
