type SimulationMessage =
  | { type: 'narration_update'; content: string }
  | { type: 'character_response'; character_id: string; content: string }
  | { type: 'world_state_patch'; state: any }
  | { type: 'timeline_branch_created'; branch: any }
  | { type: 'sources_update'; sources: any[] }
  | { type: 'simulation_complete' }

interface SimulationWebSocketDelegate {
  onNarrationUpdate?: (content: string) => void
  onCharacterResponse?: (characterId: string, content: string) => void
  onWorldStatePatch?: (state: any) => void
  onTimelineBranchCreated?: (branch: any) => void
  onSourcesUpdate?: (sources: any[]) => void
  onSimulationComplete?: () => void
}

class SimulationWebSocket {
  private socket: WebSocket | null = null
  private delegate: SimulationWebSocketDelegate = {}

  connect(worldInstanceId: string) {
    if (this.socket?.readyState === WebSocket.OPEN) return

    const baseUrl = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'
    const wsUrl = baseUrl.replace(/^http/, 'ws') + `/ws/simulation/${worldInstanceId}`

    this.socket = new WebSocket(wsUrl)

    this.socket.addEventListener('open', () => {
      console.log('Connected to simulation server')
    })

    this.socket.addEventListener('message', (event) => {
      try {
        const message = JSON.parse(event.data) as SimulationMessage
        switch (message.type) {
          case 'narration_update':
            this.delegate.onNarrationUpdate?.(message.content)
            break
          case 'character_response':
            this.delegate.onCharacterResponse?.(message.character_id, message.content)
            break
          case 'world_state_patch':
            this.delegate.onWorldStatePatch?.(message.state)
            break
          case 'timeline_branch_created':
            this.delegate.onTimelineBranchCreated?.(message.branch)
            break
          case 'sources_update':
            this.delegate.onSourcesUpdate?.(message.sources)
            break
          case 'simulation_complete':
            this.delegate.onSimulationComplete?.()
            break
        }
      } catch (error) {
        console.error('Unable to parse websocket message', error)
      }
    })

    this.socket.addEventListener('close', () => {
      console.log('Disconnected from simulation server')
      this.socket = null
    })
  }

  setDelegate(delegate: SimulationWebSocketDelegate) {
    this.delegate = delegate
  }

  sendUserAction(action: string, context?: any, worldState?: any, characterStates?: any) {
    if (!this.socket || this.socket.readyState !== WebSocket.OPEN) {
      console.error('Socket not connected')
      return
    }

    this.socket.send(
      JSON.stringify({
        type: 'user_action',
        action,
        context: context || {},
        world_state: worldState || {},
        character_states: characterStates || {}
      })
    )
  }

  disconnect() {
    if (this.socket) {
      this.socket.close()
      this.socket = null
    }
  }

  isConnected(): boolean {
    return this.socket?.readyState === WebSocket.OPEN
  }
}

export const simulationWS = new SimulationWebSocket()
