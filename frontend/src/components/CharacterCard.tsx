'use client'

import { motion } from 'framer-motion'

interface CharacterCardProps {
  name: string
  role: string
  mood: 'neutral' | 'angry' | 'happy' | 'thoughtful' | 'concerned'
  goals: string[]
  relationships: { [key: string]: string }
  isActive?: boolean
  onNameChange?: (newName: string) => void
}

const moodColors = {
  neutral: 'bg-museum-marble',
  angry: 'bg-royal-crimson',
  happy: 'bg-green-400',
  thoughtful: 'bg-futuristic-blue',
  concerned: 'bg-royal-gold'
}

export default function CharacterCard({
  name,
  role,
  mood,
  goals,
  relationships,
  isActive = false,
  onNameChange
}: CharacterCardProps) {
  return (
    <motion.div
      initial={{ opacity: 0, scale: 0.9 }}
      animate={{ opacity: 1, scale: 1 }}
      className={`card ${isActive ? 'ring-2 ring-royal-gold shadow-[0_0_20px_rgba(223,178,71,0.2)]' : ''}`}
    >
      <div className="flex items-center justify-between mb-4">
        {onNameChange ? (
          <input
            type="text"
            value={name}
            onChange={(e) => onNameChange(e.target.value)}
            className="text-xl font-serif text-royal-gold bg-transparent border-b border-royal-gold/15 focus:border-royal-gold focus:outline-none w-[80%] px-1 py-0.5 rounded transition-all duration-300 font-bold hover:bg-black/25"
            title="Click to edit character name"
          />
        ) : (
          <h3 className="text-xl font-serif text-royal-gold font-bold">{name}</h3>
        )}
        <div className={`w-3 h-3 rounded-full ${moodColors[mood] || 'bg-museum-marble'} animate-pulse`} />
      </div>
      
      <p className="text-sm text-museum-marble/70 mb-4 italic">{role}</p>
      
      <div className="mb-4">
        <h4 className="text-xs font-serif font-bold uppercase tracking-wider text-royal-gold/80 mb-2">Current Goals</h4>
        <ul className="text-sm text-museum-marble/90 space-y-1">
          {goals.map((goal, index) => (
            <li key={index} className="flex items-center">
              <span className="w-1.5 h-1.5 bg-royal-gold rounded-full mr-2" />
              {goal}
            </li>
          ))}
        </ul>
      </div>
      
      {Object.keys(relationships).length > 0 && (
        <div>
          <h4 className="text-xs font-serif font-bold uppercase tracking-wider text-royal-gold/80 mb-2">Key Relationships</h4>
          <div className="flex flex-wrap gap-2">
            {Object.entries(relationships).map(([person, relation]) => (
              <span
                key={person}
                className="px-2 py-1 bg-royal-gold/10 text-royal-gold border border-royal-gold/25 rounded-md text-xs font-serif"
              >
                {person}: {relation}
              </span>
            ))}
          </div>
        </div>
      )}
    </motion.div>
  )
}