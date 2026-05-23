'use client'

import { motion } from 'framer-motion'
import { TimelineBranch } from '@/lib/api'

export default function TimelineBranchTree({ branches }: { branches: TimelineBranch[] }) {
  return (
    <div className="space-y-4">
      {branches.map((branch, index) => (
        <motion.div
          key={branch.id}
          initial={{ opacity: 0, x: -20 }}
          animate={{ opacity: 1, x: 0 }}
          transition={{ delay: index * 0.08 }}
          className="relative border-l border-museum-gold/40 pl-6"
        >
          <div className="absolute -left-2 top-2 h-4 w-4 rounded-full bg-museum-gold" />
          <div className="card">
            <div className="flex items-start justify-between gap-4">
              <div>
                <h3 className="font-serif text-xl text-museum-gold">{branch.name}</h3>
                <p className="mt-2 text-sm text-museum-marble/70">{branch.divergence}</p>
              </div>
              <span className="rounded border border-museum-gold/30 px-2 py-1 text-xs text-museum-gold">
                {branch.canonical ? 'Canonical' : 'Simulated'}
              </span>
            </div>
            <p className="mt-4 text-sm leading-relaxed text-museum-marble">{branch.causal_explanation}</p>
          </div>
        </motion.div>
      ))}
    </div>
  )
}
