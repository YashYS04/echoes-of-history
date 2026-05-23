'use client'

import { motion } from 'framer-motion'

interface WorldStateSidebarProps {
  unrest: number
  activeFactions: number
  totalResources: number
  currentEvents: number
  era: string
  factions: { [key: string]: { power: number; influence: number } }
}

export default function WorldStateSidebar({
  unrest,
  activeFactions,
  totalResources,
  currentEvents,
  era,
  factions
}: WorldStateSidebarProps) {
  const getUnrestColor = (level: number) => {
    if (level < 0.3) return 'text-green-400'
    if (level < 0.7) return 'text-yellow-400'
    return 'text-red-400'
  }

  return (
    <motion.div
      initial={{ x: 300, opacity: 0 }}
      animate={{ x: 0, opacity: 1 }}
      className="w-80 bg-black/40 backdrop-blur-sm border-l border-museum-gold/20 p-6"
    >
      <h3 className="text-lg font-serif text-museum-gold mb-6">World State</h3>
      
      <div className="space-y-6">
        {/* Era */}
        <div>
          <div className="text-sm text-museum-marble/60 mb-1">Era</div>
          <div className="text-museum-gold font-semibold">{era}</div>
        </div>

        {/* Unrest */}
        <div>
          <div className="flex justify-between text-sm mb-2">
            <span className="text-museum-marble/60">Social Unrest</span>
            <span className={getUnrestColor(unrest)}>{Math.round(unrest * 100)}%</span>
          </div>
          <div className="w-full bg-black/40 rounded-full h-2">
            <motion.div
              initial={{ width: 0 }}
              animate={{ width: `${unrest * 100}%` }}
              className={`h-2 rounded-full ${unrest < 0.3 ? 'bg-green-400' : unrest < 0.7 ? 'bg-yellow-400' : 'bg-red-400'}`}
            />
          </div>
        </div>

        {/* Stats */}
        <div className="grid grid-cols-2 gap-4">
          <div className="text-center">
            <div className="text-2xl font-bold text-futuristic-blue">{activeFactions}</div>
            <div className="text-xs text-museum-marble/60">Active Factions</div>
          </div>
          <div className="text-center">
            <div className="text-2xl font-bold text-museum-gold">{totalResources}</div>
            <div className="text-xs text-museum-marble/60">Total Resources</div>
          </div>
        </div>

        {/* Current Events */}
        <div>
          <div className="text-sm text-museum-marble/60 mb-2">Current Events</div>
          <div className="text-museum-marble">{currentEvents} active</div>
        </div>

        {/* Factions */}
        <div>
          <div className="text-sm text-museum-marble/60 mb-3">Faction Powers</div>
          <div className="space-y-2">
            {Object.entries(factions).map(([name, data]) => (
              <div key={name} className="flex items-center justify-between">
                <span className="text-sm text-museum-marble capitalize">{name}</span>
                <div className="flex items-center space-x-2">
                  <div className="w-16 bg-black/40 rounded-full h-1.5">
                    <div
                      className="bg-museum-gold h-1.5 rounded-full"
                      style={{ width: `${data.power * 100}%` }}
                    />
                  </div>
                  <span className="text-xs text-museum-gold">{Math.round(data.power * 100)}%</span>
                </div>
              </div>
            ))}
          </div>
        </div>
      </div>
    </motion.div>
  )
}