from __future__ import annotations

from typing import Any, Dict, List, TypedDict, Optional

from langgraph.graph import END, StateGraph

from ai.gemma_client import gemma_client
from simulation.character_manager import CharacterManager


class DebateState(TypedDict):
    topic: str
    world_id: str
    round_count: int
    transcript: List[Dict[str, Any]]
    relationship_updates: Dict[str, Dict[str, float]]
    custom_names: Optional[Dict[str, str]]


async def run_debate_rounds(state: DebateState) -> DebateState:
    import asyncio
    manager = CharacterManager()
    world_id = state.get("world_id", "roman-senate-44bce")
    manager.load_characters_for_world(world_id)
    characters = list(manager.characters.values())[:5]

    # Apply custom name overrides
    custom_names = state.get("custom_names") or {}
    for character in characters:
        if character.id in custom_names and custom_names[character.id]:
            character.name = custom_names[character.id]

    for round_number in range(1, state.get("round_count", 3) + 1):
        transcript_text = "\n".join([f"{t['speaker_name']}: {t['content']}" for t in state.get("transcript", [])[-6:]])
        
        async def generate_for_char(character):
            prompt = (
                f"You are {character.name}. Debate topic: {state['topic']}. "
                f"Round {round_number}. Speak in your historical stance, make one claim, and respond to prior arguments.\n"
                f"Prior arguments:\n{transcript_text}"
            )
            return await gemma_client.generate(prompt, max_tokens=180)
            
        contents = await asyncio.gather(*(generate_for_char(char) for char in characters))
        
        for character, content in zip(characters, contents):
            state["transcript"].append(
                {
                    "round": round_number,
                    "speaker": character.id,
                    "speaker_name": character.name,
                    "content": content,
                }
            )

    state["relationship_updates"] = {
        "caesar": {"brutus": -0.04, "cicero": -0.02},
        "brutus": {"caesar": -0.03},
    }
    return state


debate_graph = StateGraph(DebateState)
debate_graph.add_node("run_debate_rounds", run_debate_rounds)
debate_graph.set_entry_point("run_debate_rounds")
debate_graph.add_edge("run_debate_rounds", END)
compiled_debate_graph = debate_graph.compile()
