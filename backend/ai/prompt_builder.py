from typing import Dict, List, Any
from pydantic import BaseModel

class CharacterPrompt(BaseModel):
    name: str
    biography: str
    ideology: str
    goals: str
    secrets: str
    emotional_state: str
    relationships: Dict[str, str]

class WorldStatePrompt(BaseModel):
    factions: Dict[str, Any]
    resources: Dict[str, Any]
    laws: List[str]
    unrest: float
    alliances: Dict[str, List[str]]
    current_events: List[str]
    locations: Dict[str, str]

class PromptBuilder:
    @staticmethod
    def _read(data: Any, key: str, default: Any = None) -> Any:
        if isinstance(data, dict):
            return data.get(key, default)
        return getattr(data, key, default)

    @staticmethod
    def build_character_prompt(character: CharacterPrompt, context: str, user_action: str) -> str:
        return f"""You are {PromptBuilder._read(character, "name", "Unknown")}, a historical figure.

Biography: {PromptBuilder._read(character, "biography", "")}
Ideology: {PromptBuilder._read(character, "ideology", "")}
Goals: {PromptBuilder._read(character, "goals", "")}
Secrets: {PromptBuilder._read(character, "secrets", "")}
Current Emotional State: {PromptBuilder._read(character, "emotional_state", "neutral")}
Relationships: {PromptBuilder._read(character, "relationships", PromptBuilder._read(character, "relationship_graph", {}))}

Context: {context}

User Action: {user_action}

Respond in character, maintaining historical authenticity and your personality. Reference past interactions if relevant."""

    @staticmethod
    def build_world_simulation_prompt(world_state: WorldStatePrompt, user_action: str) -> str:
        return f"""You are the World Simulation Engine for Echoes of History.

Current World State:
Factions: {PromptBuilder._read(world_state, "factions", {})}
Resources: {PromptBuilder._read(world_state, "resources", {})}
Laws: {PromptBuilder._read(world_state, "laws", [])}
Unrest Level: {PromptBuilder._read(world_state, "unrest", 0)}
Alliances: {PromptBuilder._read(world_state, "alliances", {})}
Current Events: {PromptBuilder._read(world_state, "current_events", [])}
Locations: {PromptBuilder._read(world_state, "locations", {})}

User Action: {user_action}

Simulate one world tick: Update state, generate potential events, provide narration cues. Output as JSON with keys: state_changes, potential_events, narration_cues."""

    @staticmethod
    def build_narration_prompt(scene: str, mood: str, stakes: str, era: str) -> str:
        return f"""You are the Cinematic Narration Engine.

Scene: {scene}
Mood: {mood}
Stakes: {stakes}
Era: {era}

Generate immersive narration that reflects the location, time, mood, tension, weather, and crowd behavior. Avoid modern slang; match tone to era and stakes. Keep it concise but evocative."""

    @staticmethod
    def build_debate_prompt(characters: List[CharacterPrompt], topic: str, round_num: int) -> str:
        char_descriptions = "\n".join([f"- {c.name}: {c.ideology}" for c in characters])
        return f"""You are moderating a historical debate.

Characters:
{char_descriptions}

Topic: {topic}
Round: {round_num}

Orchestrate debate turns with distinct perspectives, rebuttals, and concessions. Output structured transcript with speaker labels."""
