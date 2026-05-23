from langgraph.graph import StateGraph, END
from typing import TypedDict, Annotated, List, Dict, Any
import json
from ai.gemma_client import gemma_client
from ai.prompt_builder import PromptBuilder
from ai.safety import safety_policy
from rag.citation_formatter import format_citations
from simulation.event_simulator import EventSimulator
from simulation.timeline_engine import timeline_engine
from simulation.world_state_manager import WorldStateManager
from simulation.character_manager import CharacterManager
from memory.retrieval import MemoryRetriever
from rag.retriever import RAGRetriever

class SimulationState(TypedDict):
    user_action: str
    context: Dict[str, Any]
    world_state: Dict[str, Any]
    character_states: Dict[str, Dict[str, Any]]
    retrieved_memories: List[str]
    retrieved_sources: List[Dict[str, Any]]
    simulation_output: Dict[str, Any]
    narration: str
    dialogue_responses: Dict[str, str]
    citations: List[Dict[str, str]]
    timeline_branch: Dict[str, Any]

async def retrieve_context(state: SimulationState) -> SimulationState:
    """Retrieve relevant context from memory and RAG"""
    retriever = MemoryRetriever()
    rag = RAGRetriever()
    
    memories = await retriever.retrieve(state["user_action"])
    sources = await rag.retrieve(state["user_action"])
    
    state["retrieved_memories"] = memories
    state["retrieved_sources"] = sources
    state["citations"] = format_citations(sources)
    return state

async def simulate_world_tick(state: SimulationState) -> SimulationState:
    """Simulate world state changes"""
    world_manager = WorldStateManager()
    prompt_builder = PromptBuilder()
    
    prompt = prompt_builder.build_world_simulation_prompt(
        world_state=state["world_state"],
        user_action=state["user_action"]
    )
    
    response = await gemma_client.generate(prompt)
    simulation_output = parse_simulation_output(response)
    event_result = EventSimulator().simulate(state["user_action"], state["world_state"])
    simulation_output["state_changes"] = merge_state_changes(
        event_result.state_changes,
        simulation_output.get("state_changes", {}),
    )
    
    # Update world state
    new_state = world_manager.update_state(state["world_state"], simulation_output["state_changes"])
    
    state["world_state"] = new_state
    state["simulation_output"] = simulation_output
    branch = timeline_engine.maybe_branch(state["user_action"], new_state)
    state["timeline_branch"] = branch.__dict__ if branch else {}
    return state

async def generate_character_responses(state: SimulationState) -> SimulationState:
    """Generate dialogue from relevant characters"""
    character_manager = CharacterManager()
    
    # Load characters for this world instance or world ID
    world_id = state.get("context", {}).get("world_id")
    world_instance_id = state.get("context", {}).get("world_instance_id")
    if world_instance_id:
        character_manager.load_characters(world_instance_id)
    elif world_id:
        character_manager.load_characters_for_world(world_id)

    # Apply character name overrides from frontend custom name edits
    char_states = state.get("character_states") or {}
    for char_id, custom_state in char_states.items():
        if char_id in character_manager.characters and custom_state and "name" in custom_state:
            character_manager.characters[char_id].name = custom_state["name"]
            
    prompt_builder = PromptBuilder()
    
    responses = {}
    relevant_characters = character_manager.get_relevant_characters(state["user_action"], state["world_state"])
    
    for char_id, char_data in relevant_characters.items():
        prompt = prompt_builder.build_character_prompt(
            character=char_data,
            context=f"Memories: {state['retrieved_memories']}\nSources: {state['retrieved_sources']}",
            user_action=state["user_action"]
        )
        response = await gemma_client.generate(prompt)
        responses[char_id] = response
    
    state["dialogue_responses"] = responses
    return state

async def generate_narration(state: SimulationState) -> SimulationState:
    """Generate cinematic narration"""
    prompt_builder = PromptBuilder()
    narration_cues = state["simulation_output"].get("narration_cues", {})
    if not isinstance(narration_cues, dict):
        narration_cues = {}
    
    prompt = prompt_builder.build_narration_prompt(
        scene=narration_cues.get("scene", "Unknown"),
        mood=narration_cues.get("mood", "Neutral"),
        stakes=narration_cues.get("stakes", "Low"),
        era=state["world_state"].get("era", "Unknown")
    )
    
    narration = await gemma_client.generate(prompt, max_tokens=200)
    state["narration"] = narration
    return state

async def persist_state(state: SimulationState) -> SimulationState:
    """Persist updated state to database"""
    # Implementation would save to Supabase
    # For now, just return state
    timeline_engine.create_checkpoint(
        state.get("timeline_branch", {}).get("id", "canonical"),
        state["world_state"],
        state["user_action"],
    )
    return state

# Define the graph
simulation_graph = StateGraph(SimulationState)

simulation_graph.add_node("retrieve_context", retrieve_context)
simulation_graph.add_node("simulate_world_tick", simulate_world_tick)
simulation_graph.add_node("generate_character_responses", generate_character_responses)
simulation_graph.add_node("generate_narration", generate_narration)
simulation_graph.add_node("persist_state", persist_state)

simulation_graph.set_entry_point("retrieve_context")
simulation_graph.add_edge("retrieve_context", "simulate_world_tick")
simulation_graph.add_edge("simulate_world_tick", "generate_character_responses")
simulation_graph.add_edge("generate_character_responses", "generate_narration")
simulation_graph.add_edge("generate_narration", "persist_state")
simulation_graph.add_edge("persist_state", END)

compiled_simulation_graph = simulation_graph.compile()

def parse_simulation_output(response: str) -> Dict[str, Any]:
    """Parse model JSON, including common fenced-code responses."""
    cleaned = response.strip()
    if cleaned.startswith("```"):
        cleaned = cleaned.strip("`")
        if cleaned.lower().startswith("json"):
            cleaned = cleaned[4:].strip()

    try:
        parsed = json.loads(cleaned)
    except json.JSONDecodeError:
        parsed = {}

    if not isinstance(parsed, dict):
        parsed = {}

    state_changes = parsed.get("state_changes", {})
    potential_events = parsed.get("potential_events", [])
    narration_cues = parsed.get("narration_cues", {})

    return {
        "state_changes": state_changes if isinstance(state_changes, dict) else {},
        "potential_events": potential_events if isinstance(potential_events, list) else [],
        "narration_cues": narration_cues if isinstance(narration_cues, dict) else {},
    }


def merge_state_changes(primary: Dict[str, Any], secondary: Dict[str, Any]) -> Dict[str, Any]:
    merged = dict(primary)
    for key, value in secondary.items():
        if isinstance(value, dict) and isinstance(merged.get(key), dict):
            merged[key] = {**merged[key], **value}
        elif isinstance(value, list) and isinstance(merged.get(key), list):
            merged[key] = [*merged[key], *value]
        else:
            merged[key] = value
    return merged
