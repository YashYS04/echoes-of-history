'use client'

import { useEffect, useState } from 'react'
import Link from 'next/link'
import { motion } from 'framer-motion'
import { apiClient } from '@/lib/api'

export default function SavedSimulationsPage() {
  const [saves, setSaves] = useState<any[]>([])

  useEffect(() => {
    apiClient.getSaves().then(setSaves).catch(() => setSaves([]))
  }, [])

  return (
    <main className="min-h-screen bg-museum-dark px-4 py-10">
      <div className="mx-auto max-w-5xl">
        <motion.h1 initial={{ opacity: 0, y: 20 }} animate={{ opacity: 1, y: 0 }} className="font-serif text-4xl text-museum-gold">
          Saved Simulations
        </motion.h1>
        <div className="mt-8 grid gap-4 md:grid-cols-2">
          {saves.map((save) => (
            <article key={save.id} className="card">
              <h2 className="font-serif text-xl text-museum-gold">{save.world_name}</h2>
              <p className="mt-3 text-sm text-museum-marble/80">{save.summary}</p>
              <p className="mt-3 text-xs uppercase tracking-[0.18em] text-museum-marble/50">
                {new Date(save.last_active).toLocaleString()}
              </p>
              <Link href="/worlds" className="mt-4 inline-block text-sm text-futuristic-blue">Resume from world selection</Link>
            </article>
          ))}
        </div>
      </div>
    </main>
  )
}
