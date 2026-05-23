import { createClient } from '@supabase/supabase-js'

const supabaseUrl = process.env.NEXT_PUBLIC_SUPABASE_URL
const supabaseAnonKey = process.env.NEXT_PUBLIC_SUPABASE_ANON_KEY

export const supabase = supabaseUrl && supabaseAnonKey ? createClient(supabaseUrl, supabaseAnonKey) : null

export interface World {
  id: string
  name: string
  description: string
  era: string
}

export interface WorldInstance {
  id: string
  world_id: string
  state: any
  last_active: string
}

export interface TimelineBranch {
  id: string
  name: string
  parent_id?: string | null
  divergence: string
  causal_explanation: string
  created_at: string
  canonical: boolean
}

export interface DebateTurn {
  round: number
  speaker: string
  speaker_name: string
  content: string
}

export class APIClient {
  private baseUrl = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'

  async getWorlds(): Promise<World[]> {
    const response = await fetch(`${this.baseUrl}/worlds/`)
    if (!response.ok) throw new Error('Failed to fetch worlds')
    return response.json()
  }

  async getWorld(worldId: string): Promise<World> {
    const response = await fetch(`${this.baseUrl}/worlds/${worldId}`)
    if (!response.ok) throw new Error('Failed to fetch world')
    return response.json()
  }

  async createWorldInstance(worldId: string): Promise<WorldInstance> {
    let userId = 'demo-user'

    if (supabase) {
      const { data: { user } } = await supabase.auth.getUser()
      if (user?.id) {
        userId = user.id
      }
    }

    const response = await fetch(`${this.baseUrl}/worlds/${worldId}/instances`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({ user_id: userId })
    })
    if (!response.ok) throw new Error('Failed to create world instance')
    return response.json()
  }

  async getWorldInstance(instanceId: string): Promise<WorldInstance> {
    const response = await fetch(`${this.baseUrl}/worlds/instances/${instanceId}`)
    if (!response.ok) throw new Error('Failed to fetch world instance')
    return response.json()
  }

  async getTimelineBranches(): Promise<TimelineBranch[]> {
    const response = await fetch(`${this.baseUrl}/timelines/branches`)
    if (!response.ok) throw new Error('Failed to fetch timeline branches')
    const data = await response.json()
    return data.branches
  }

  async getCharacters(worldId: string): Promise<any[]> {
    const response = await fetch(`${this.baseUrl}/worlds/${worldId}/characters`)
    if (!response.ok) throw new Error('Failed to fetch characters')
    return response.json()
  }

  async runDebate(topic: string, roundCount = 5, worldId = 'roman-senate-44bce', customNames?: Record<string, string>): Promise<{ transcript: DebateTurn[]; relationship_updates: any }> {
    const response = await fetch(`${this.baseUrl}/debates/run`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ topic, round_count: roundCount, world_id: worldId, custom_names: customNames })
    })
    if (!response.ok) throw new Error('Failed to run debate')
    return response.json()
  }

  async projectAlternateHistory(premise: string, horizonTicks = 5): Promise<any> {
    const response = await fetch(`${this.baseUrl}/alt-history/project`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ premise, horizon_ticks: horizonTicks })
    })
    if (!response.ok) throw new Error('Failed to project alternate history')
    return response.json()
  }

  async getSaves(): Promise<any[]> {
    const response = await fetch(`${this.baseUrl}/saves/`)
    if (!response.ok) throw new Error('Failed to fetch saves')
    const data = await response.json()
    return data.saves
  }
}

export const apiClient = new APIClient()
