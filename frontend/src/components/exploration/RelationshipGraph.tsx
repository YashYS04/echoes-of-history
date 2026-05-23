'use client'

import { motion } from 'framer-motion'

const relationships = [
  ['Caesar', 'Brutus', 'strained trust'],
  ['Caesar', 'Antony', 'military loyalty'],
  ['Brutus', 'Cassius', 'conspiratorial confidence'],
  ['Akbar', 'Birbal', 'trusted counsel'],
  ['Akbar', 'Conservative Cleric', 'ideological tension']
]

export default function RelationshipGraph() {
  return (
    <div className="grid gap-3 md:grid-cols-2">
      {relationships.map(([from, to, label], index) => (
        <motion.div
          key={`${from}-${to}`}
          initial={{ opacity: 0, y: 12 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: index * 0.06 }}
          className="rounded border border-museum-gold/20 bg-black/20 p-4"
        >
          <div className="flex items-center justify-between gap-3 text-sm">
            <span className="text-museum-gold">{from}</span>
            <span className="h-px flex-1 bg-museum-gold/30" />
            <span className="text-museum-gold">{to}</span>
          </div>
          <p className="mt-2 text-xs uppercase tracking-[0.18em] text-museum-marble/60">{label}</p>
        </motion.div>
      ))}
    </div>
  )
}
