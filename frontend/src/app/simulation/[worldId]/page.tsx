'use client'

import { useState, useEffect, useRef } from 'react'
import { motion } from 'framer-motion'
import { useParams, useRouter } from 'next/navigation'
import { simulationWS } from '@/lib/websocket'
import { apiClient } from '@/lib/api'
import CharacterCard from '@/components/CharacterCard'
import ScenePanel from '@/components/ScenePanel'
import WorldStateSidebar from '@/components/WorldStateSidebar'
import SourcesPanel from '@/components/SourcesPanel'

interface Character {
  id: string
  name: string
  role: string
  mood: 'neutral' | 'angry' | 'happy' | 'thoughtful' | 'concerned'
  goals: string[]
  relationships: { [key: string]: string }
}

interface WorldState {
  unrest: number
  activeFactions: number
  totalResources: number
  currentEvents: number
  era: string
  factions: { [key: string]: { power: number; influence: number } }
}

export default function SimulationPage() {
  const params = useParams()
  const router = useRouter()
  const worldId = params.worldId as string
  const [worldName, setWorldName] = useState<string>('Historical World')
  const [worldInstanceId, setWorldInstanceId] = useState<string>('')
  const [userInput, setUserInput] = useState('')
  const [narration, setNarration] = useState('Entering historical world... Loading environment.')
  const [characters, setCharacters] = useState<Character[]>([])
  
  const [locations, setLocations] = useState<Record<string, string>>({})
  const [currentLocation, setCurrentLocation] = useState('default')
  const [currentLocationName, setCurrentLocationName] = useState('Historical Site')

  const [worldState, setWorldState] = useState<WorldState>({
    unrest: 0.1,
    activeFactions: 0,
    totalResources: 0,
    currentEvents: 0,
    era: 'Loading...',
    factions: {}
  })
  const [isStreaming, setIsStreaming] = useState(false)
  const [sources, setSources] = useState<any[]>([])
  const [branchNotice, setBranchNotice] = useState<string>('')
  const inputRef = useRef<HTMLInputElement>(null)

  const [characterResponses, setCharacterResponses] = useState<{ character_id: string; content: string }[]>([])

  useEffect(() => {
    const initializeSimulation = async () => {
      try {
        // Fetch World info first
        const worldInfo = await apiClient.getWorld(worldId)
        setWorldName(worldInfo.name)

        // Create Instance
        const instance = await apiClient.createWorldInstance(worldId)
        setWorldInstanceId(instance.id)
        
        // Connect WebSocket
        simulationWS.connect(instance.id)

        // Set socket callbacks
        simulationWS.setDelegate({
          onNarrationUpdate: (content) => {
            setNarration(content)
            setIsStreaming(false)
          },
          onCharacterResponse: (characterId, content) => {
            // Map character name if custom name exists
            setCharacterResponses((prev) => [...prev, { character_id: characterId, content }])
          },
          onWorldStatePatch: (state) => {
            setWorldState((prev) => {
              const nextState = { ...prev, ...state }
              // recalculate total resources sum if resources updated
              if (state.resources) {
                nextState.totalResources = Object.values(state.resources).reduce(
                  (a: any, b: any) => a + (typeof b === 'number' ? b : 0),
                  0
                ) as number
              }
              if (state.factions) {
                nextState.activeFactions = Object.keys(state.factions).length
              }
              return nextState
            })
          },
          onTimelineBranchCreated: (branch) => {
            setBranchNotice(`${branch.name}: ${branch.causal_explanation}`)
          },
          onSourcesUpdate: (nextSources) => {
            setSources(nextSources)
          },
          onSimulationComplete: () => {
            setIsStreaming(false)
          }
        })

        // Apply state variables from the database/demo template
        if (instance.state) {
          const stateData = instance.state
          
          // Calculate total resources sum
          const totalRes = Object.values(stateData.resources || {}).reduce(
            (a: any, b: any) => a + (typeof b === 'number' ? b : 0),
            0
          ) as number
          
          setWorldState({
            unrest: stateData.unrest ?? 0.15,
            activeFactions: Object.keys(stateData.factions || {}).length,
            totalResources: totalRes || 1000,
            currentEvents: (stateData.current_events || []).length,
            era: stateData.era || worldInfo.era || 'Historical Era',
            factions: stateData.factions || {}
          })

          // Setup locations dropdown
          if (stateData.locations) {
            setLocations(stateData.locations)
            const locKeys = Object.keys(stateData.locations)
            if (locKeys.length > 0) {
              setCurrentLocation(locKeys[0])
              setCurrentLocationName(stateData.locations[locKeys[0]])
            }
          }
        }

        // Dynamically load characters from backend API
        const dbChars = await apiClient.getCharacters(worldId)
        const mappedChars = dbChars.map((c: any) => ({
          id: c.id,
          name: c.name,
          role: c.biography || c.ideology || 'Historical Figure',
          mood: c.mood || 'neutral',
          goals: c.goals || [],
          relationships: c.relationships || {}
        }))
        setCharacters(mappedChars)
        setNarration(`Welcome to the ${worldInfo.name}. You are currently at the ${Object.values(instance.state.locations || {})[0] || 'Assembly'}. Make your opening choice.`)
      } catch (error) {
        console.error('Failed to initialize simulation:', error)
        setNarration('Failed to load this world. Please check if the backend is running.')
      }
    }

    if (worldId) {
      initializeSimulation()
    }

    return () => {
      simulationWS.disconnect()
    }
  }, [worldId])

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    if (!userInput.trim() || !worldInstanceId) return

    setIsStreaming(true)
    setCharacterResponses([]) // Clear responses for the new turn

    // Form character name overrides payload
    const characterStates = characters.reduce((acc, char) => {
      acc[char.id] = { name: char.name }
      return acc
    }, {} as Record<string, { name: string }>)

    // Trigger action with current location, worldId context, and custom names mapping
    simulationWS.sendUserAction(
      userInput.trim(),
      {
        current_location: currentLocation,
        active_characters: characters.map(c => c.id),
        world_id: worldId
      },
      worldState,
      characterStates
    )

    setUserInput('')
  }

  const handleLocationChange = (locKey: string) => {
    setCurrentLocation(locKey)
    setCurrentLocationName(locations[locKey] || locKey)
  }

  // Map backend raw character response ID to the custom overridden name
  const getCharacterDisplayName = (charId: string) => {
    const char = characters.find(c => c.id === charId)
    return char ? char.name : charId
  }

  return (
    <div className="min-h-screen bg-royal-dark flex flex-col md:flex-row relative">
      {/* Background radial effects */}
      <div className="absolute inset-0 bg-[radial-gradient(circle_at_0%_0%,rgba(30,27,48,0.4),transparent_50%)] pointer-events-none" />

      {/* Main Content */}
      <div className="flex-1 flex flex-col min-w-0">
        {/* Header */}
        <header className="bg-black/35 backdrop-blur-md border-b border-royal-gold/15 p-4 flex flex-col sm:flex-row justify-between items-start sm:items-center gap-2">
          <div className="flex items-center gap-3">
            <button 
              onClick={() => router.push('/worlds')}
              className="text-xs font-serif uppercase border border-royal-gold/30 hover:border-royal-gold text-royal-gold px-2.5 py-1 rounded transition-all"
            >
              &larr; Exit
            </button>
            <h1 className="text-xl font-serif text-royal-gold tracking-wide text-glow font-bold">{worldName}</h1>
          </div>
          {worldInstanceId && (
            <div className="text-xs font-mono text-museum-marble/40 bg-black/20 px-3 py-1 rounded border border-royal-gold/10">
              Instance ID: <span className="text-royal-gold">{worldInstanceId.slice(0, 13)}</span>
            </div>
          )}
        </header>

        {/* Action Panel */}
        <div className="flex-1 p-6 overflow-y-auto space-y-6">
          <ScenePanel
            narration={narration}
            location={currentLocationName}
            time={worldState.era}
            weather="Skies reflecting the tension of the moment"
            crowdBehavior="Advisors and commoners watching carefully"
            isStreaming={isStreaming}
          />

          {branchNotice && (
            <div className="card border-l-4 border-l-royal-gold bg-royal-indigo/20 shadow-lg">
              <div className="text-xs font-serif font-bold uppercase tracking-[0.2em] text-royal-gold">Timeline Branch Created</div>
              <p className="mt-2 text-sm text-museum-marble italic font-serif">&quot;{branchNotice}&quot;</p>
            </div>
          )}

          {/* Character Cards Section */}
          <div>
            <h2 className="text-sm font-serif font-bold uppercase tracking-[0.2em] text-royal-gold/80 mb-4">Historical Figures present</h2>
            <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-6">
              {characters.map((character) => (
                <CharacterCard
                  key={character.id}
                  name={character.name}
                  role={character.role}
                  mood={character.mood}
                  goals={character.goals}
                  relationships={character.relationships}
                  isActive={false}
                  onNameChange={(newName) => {
                    setCharacters((prev) =>
                      prev.map((c) => (c.id === character.id ? { ...c, name: newName } : c))
                    )
                  }}
                />
              ))}
            </div>
          </div>

          {/* Dialogue Responses transcript */}
          {characterResponses.length > 0 && (
            <div className="card bg-royal-dark/40 border border-royal-gold/20">
              <h2 className="text-lg font-serif text-royal-gold mb-4 border-b border-royal-gold/10 pb-2 font-bold tracking-wide">Historical Dialogue</h2>
              <div className="space-y-4 text-museum-marble">
                {characterResponses.map((response, index) => (
                  <div 
                    key={`${response.character_id}-${index}`}
                    className="border-l-2 border-royal-gold/30 pl-4 py-1 hover:border-royal-gold transition-all"
                  >
                    <div className="text-xs font-serif font-bold text-royal-gold uppercase tracking-[0.1em] mb-1">
                      {getCharacterDisplayName(response.character_id)}
                    </div>
                    <div className="text-base leading-relaxed italic text-museum-marble/90">&quot;{response.content}&quot;</div>
                  </div>
                ))}
              </div>
            </div>
          )}

          {/* Citation Sources panel */}
          {sources.length > 0 && (
            <div>
              <SourcesPanel sources={sources} />
            </div>
          )}

          {/* Prompt / Input Bar */}
          <div className="pt-4">
            <motion.form
              initial={{ opacity: 0, y: 15 }}
              animate={{ opacity: 1, y: 0 }}
              onSubmit={handleSubmit}
              className="card bg-black/40 border-royal-gold/25 p-4 flex flex-col md:flex-row gap-4"
            >
              {/* Location Select */}
              {Object.keys(locations).length > 0 && (
                <div className="flex flex-col gap-1 md:w-1/4 shrink-0">
                  <label className="text-xs font-serif font-bold uppercase tracking-wider text-royal-gold/75" htmlFor="location-select">Current Location</label>
                  <select
                    id="location-select"
                    value={currentLocation}
                    onChange={(e) => handleLocationChange(e.target.value)}
                    className="rounded border border-royal-gold/20 bg-royal-dark/60 text-museum-marble px-3 py-2 text-sm outline-none focus:border-royal-gold transition-all"
                  >
                    {Object.entries(locations).map(([key, name]) => (
                      <option key={key} value={key} className="bg-royal-dark text-museum-marble">
                        {key.replace('_', ' ').toUpperCase()}
                      </option>
                    ))}
                  </select>
                </div>
              )}

              {/* Action input */}
              <div className="flex-1 flex flex-col gap-1">
                <label className="text-xs font-serif font-bold uppercase tracking-wider text-royal-gold/75" htmlFor="user-action-input">Your Action</label>
                <div className="flex gap-3">
                  <input
                    id="user-action-input"
                    ref={inputRef}
                    type="text"
                    value={userInput}
                    onChange={(e) => setUserInput(e.target.value)}
                    placeholder="Enter an action or speak to the council..."
                    className="input-royal text-sm md:text-base"
                    disabled={isStreaming}
                  />
                  <button
                    type="submit"
                    disabled={isStreaming || !userInput.trim()}
                    className="btn-primary shrink-0 py-2.5 px-6 text-sm"
                  >
                    {isStreaming ? 'Simulating...' : 'Execute'}
                  </button>
                </div>
              </div>
            </motion.form>
          </div>
        </div>
      </div>

      {/* World State Sidebar */}
      <WorldStateSidebar {...worldState} />
    </div>
  )
}
