# WebSocket Event Schema

Connect to `ws://localhost:8000/ws/simulation/{world_instance_id}`.

## Client to Server

### `user_action`

```json
{
  "type": "user_action",
  "action": "I warn Caesar about betrayal",
  "context": {
    "current_location": "senate_house",
    "active_characters": ["caesar", "brutus"]
  },
  "world_state": {
    "factions": {},
    "resources": {},
    "unrest": 0.3
  },
  "character_states": {}
}
```

## Server to Client

### `token_stream`

Reserved for token-level streaming from Gemma adapters.

```json
{ "type": "token_stream", "speaker": "caesar", "token": "Rome" }
```

### `narration_update`

```json
{
  "type": "narration_update",
  "content": "The chamber tightens around the warning..."
}
```

### `character_response`

```json
{
  "type": "character_response",
  "character_id": "caesar",
  "content": "If this warning is true, then loyalty must show itself before sunset."
}
```

### `world_state_patch`

```json
{
  "type": "world_state_patch",
  "state": {
    "unrest": 0.42,
    "factions": {
      "optimates": { "power": 0.48, "influence": 0.58 }
    }
  }
}
```

### `timeline_branch_created`

```json
{
  "type": "timeline_branch_created",
  "branch": {
    "id": "branch-uuid",
    "name": "Warning Before the Ides",
    "divergence": "I warn Caesar about betrayal",
    "canonical": false
  }
}
```

### `sources_update`

```json
{
  "type": "sources_update",
  "sources": [
    {
      "id": "source-1",
      "title": "Historical Records",
      "snippet": "Julius Caesar was assassinated...",
      "citation": "Plutarch, Lives"
    }
  ]
}
```

### `debate_turn`

```json
{
  "type": "debate_turn",
  "speaker": "cicero",
  "content": "Power without restraint is not reform.",
  "round": 2,
  "topic": "Constitutional reform"
}
```

### `simulation_complete`

```json
{ "type": "simulation_complete" }
```
