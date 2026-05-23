'use client'

import { useEffect, useState } from 'react'
import { motion } from 'framer-motion'
import Link from 'next/link'
import { supabase } from '@/lib/api'

interface SavedSimulation {
  id: string
  world_name: string
  last_active: string
  progress: string
}

export default function DashboardPage() {
  const [simulations, setSimulations] = useState<SavedSimulation[]>([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const fetchSimulations = async () => {
      try {
        // Mock data for now - in real app, this would check authentication and fetch from API
        setSimulations([
          {
            id: 'sim-001',
            world_name: 'Roman Senate (44 BCE)',
            last_active: '2026-05-13T10:30:00Z',
            progress: 'Midway through Caesar reforms debate'
          },
          {
            id: 'sim-002',
            world_name: 'Mughal Court (Akbar Era)',
            last_active: '2026-05-12T15:45:00Z',
            progress: 'Exploring religious policies'
          }
        ])
      } catch (error) {
        console.error('Failed to fetch simulations:', error)
      } finally {
        setLoading(false)
      }
    }

    fetchSimulations()
  }, [])

  if (loading) {
    return (
      <div className="min-h-screen bg-museum-dark flex items-center justify-center">
        <div className="text-museum-gold text-xl">Loading your simulations...</div>
      </div>
    )
  }

  return (
    <div className="min-h-screen bg-museum-dark py-20 px-4">
      <div className="max-w-6xl mx-auto">
        <motion.h1
          initial={{ opacity: 0, y: 50 }}
          animate={{ opacity: 1, y: 0 }}
          className="text-4xl md:text-6xl font-serif text-center text-museum-gold mb-16"
        >
          Your Simulations
        </motion.h1>

        {simulations.length === 0 ? (
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            className="text-center"
          >
            <p className="text-xl text-museum-marble mb-8">
              You haven&apos;t started any simulations yet.
            </p>
            <Link href="/worlds">
              <button className="btn-primary text-lg px-8 py-4">
                Explore Worlds
              </button>
            </Link>
          </motion.div>
        ) : (
          <div className="grid md:grid-cols-2 gap-8">
            {simulations.map((sim, index) => (
              <motion.div
                key={sim.id}
                initial={{ opacity: 0, y: 50 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ delay: index * 0.1 }}
                className="card group hover:border-museum-gold/50 transition-all duration-300"
              >
                <div className="mb-4">
                  <h3 className="text-xl font-serif text-museum-gold mb-2 group-hover:text-glow">
                    {sim.world_name}
                  </h3>
                  <p className="text-museum-marble/70 text-sm mb-3">
                    Last active: {new Date(sim.last_active).toLocaleDateString()}
                  </p>
                  <p className="text-museum-marble">{sim.progress}</p>
                </div>

                <div className="flex gap-3">
                  <Link href={`/simulation/${sim.id}`}>
                    <button className="flex-1 px-4 py-2 bg-museum-gold text-museum-dark font-semibold rounded hover:bg-opacity-90 transition-all">
                      Continue
                    </button>
                  </Link>
                  <button className="px-4 py-2 border border-museum-marble/30 text-museum-marble rounded hover:bg-museum-marble/10 transition-all">
                    View Timeline
                  </button>
                </div>
              </motion.div>
            ))}
          </div>
        )}

        {/* Quick Actions */}
        <motion.div
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          transition={{ delay: 0.4 }}
          className="mt-16 grid md:grid-cols-3 gap-6"
        >
          <Link href="/worlds">
            <div className="card hover:border-museum-gold/50 transition-all cursor-pointer group">
              <h3 className="text-lg font-serif text-museum-gold mb-2 group-hover:text-glow">
                New Simulation
              </h3>
              <p className="text-museum-marble/70 text-sm">
                Start a fresh journey in a historical world
              </p>
            </div>
          </Link>

          <Link href="/timeline">
            <div className="card hover:border-museum-gold/50 transition-all cursor-pointer group">
              <h3 className="text-lg font-serif text-museum-gold mb-2 group-hover:text-glow">
                Timeline Explorer
              </h3>
              <p className="text-museum-marble/70 text-sm">
                Browse and compare different timeline branches
              </p>
            </div>
          </Link>

          <Link href="/lab">
            <div className="card hover:border-museum-gold/50 transition-all cursor-pointer group">
              <h3 className="text-lg font-serif text-museum-gold mb-2 group-hover:text-glow">
                Alternate History Lab
              </h3>
              <p className="text-museum-marble/70 text-sm">
                Experiment with &quot;what if&quot; scenarios
              </p>
            </div>
          </Link>
        </motion.div>
      </div>
    </div>
  )
}