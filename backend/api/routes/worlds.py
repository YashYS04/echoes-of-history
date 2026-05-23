from datetime import datetime
from uuid import uuid4

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from db.connection import get_db
from db.models import World, WorldInstance, Character
from pydantic import BaseModel
from typing import Any, Dict, List, Optional

router = APIRouter()

DEMO_WORLDS: Dict[str, Dict[str, Any]] = {
    "roman-senate-44bce": {
        "id": "roman-senate-44bce",
        "name": "Roman Senate (44 BCE)",
        "description": "Experience the political intrigue of Rome on the eve of Caesar's assassination",
        "era": "Ancient Rome",
        "template_data": {
            "factions": {
                "populares": {"power": 0.6, "influence": 0.7, "leader": "caesar"},
                "optimates": {"power": 0.4, "influence": 0.5, "leader": "cicero"},
                "military": {"power": 0.8, "influence": 0.3, "leader": "antony"},
            },
            "resources": {"wealth": 1000, "military": 500, "political_capital": 300},
            "laws": ["Lex Gabinia", "Lex Manilia"],
            "unrest": 0.3,
            "alliances": {"caesar": ["antony"], "brutus": ["cassius"]},
            "current_events": [],
            "locations": {
                "senate_house": "The Curia Julia in the Roman Forum",
                "caesar_palace": "Caesar's residence on the Palatine Hill",
                "tiber_river": "The Tiber River flowing through Rome",
            },
            "era": "44 BCE",
        },
    },
    "mughal-court-akbar": {
        "id": "mughal-court-akbar",
        "name": "Mughal Court (Akbar Era)",
        "description": "Navigate the sophisticated court politics of Emperor Akbar's reign",
        "era": "Mughal India",
        "template_data": {
            "factions": {
                "imperial_court": {"power": 0.9, "influence": 0.8, "leader": "akbar"},
                "orthodox_muslims": {"power": 0.3, "influence": 0.4, "leader": "conservative_cleric"},
                "rajput_allies": {"power": 0.5, "influence": 0.6, "leader": "man_singh"},
            },
            "resources": {"treasury": 2000, "army": 800, "navy": 100},
            "laws": ["Din-i-Ilahi", "Mansabdari System"],
            "unrest": 0.2,
            "alliances": {"akbar": ["birbal", "man_singh"]},
            "current_events": [],
            "locations": {
                "red_fort": "The magnificent Red Fort in Delhi",
                "diwan_i_aam": "Hall of Public Audience",
                "fatehpur_sikri": "Akbar's new capital city",
            },
            "era": "1560 CE",
        },
    },
    "shivaji-maharaj-court": {
        "id": "shivaji-maharaj-court",
        "name": "Shivaji Maharaj's Court",
        "description": "Experience the strategic and administrative brilliance of Chhatrapati Shivaji Maharaj's Maratha Empire.",
        "era": "Maratha Empire",
        "template_data": {
            "factions": {
                "maratha_council": {"power": 0.8, "influence": 0.9, "leader": "shivaji"},
                "mughal_diplomats": {"power": 0.5, "influence": 0.3, "leader": "aurangzeb_envoy"},
                "deccan_sultanates": {"power": 0.4, "influence": 0.4, "leader": "adil_shahi_general"},
            },
            "resources": {"treasury": 1500, "army": 1200, "naval_fleet": 300},
            "laws": ["Ashta Pradhan (Council of Eight)"],
            "unrest": 0.2,
            "alliances": {"shivaji": ["tanaji", "baji_prabhu"]},
            "current_events": [],
            "locations": {
                "raigad_fort": "The impregnable capital fort of the Maratha Empire",
                "pratapgad": "Strategic fort in the Western Ghats",
                "durbar_hall": "The royal assembly hall",
            },
            "era": "1674 CE",
        },
    },
    "nalanda-university": {
        "id": "nalanda-university",
        "name": "Ancient Nalanda University",
        "description": "Engage with scholars from across Asia at the ancient world's greatest center of learning.",
        "era": "Gupta Empire",
        "template_data": {
            "factions": {
                "buddhist_scholars": {"power": 0.7, "influence": 0.9, "leader": "silabhadra"},
                "royal_patrons": {"power": 0.9, "influence": 0.6, "leader": "harsha"},
                "visiting_monks": {"power": 0.3, "influence": 0.5, "leader": "xuanzang"},
            },
            "resources": {"manuscripts": 5000, "endowments": 1000, "reputation": 950},
            "laws": ["Monastic Code"],
            "unrest": 0.05,
            "alliances": {"silabhadra": ["xuanzang"]},
            "current_events": [],
            "locations": {
                "great_library": "Dharmaganja, the multi-story library complex",
                "lecture_halls": "Open courtyards for philosophical debates",
                "monasteries": "Residential quarters for thousands of monks",
            },
            "era": "5th Century CE",
        },
    },
    "renaissance-florence": {
        "id": "renaissance-florence",
        "name": "Renaissance Florence",
        "description": "Navigate the art, politics, and power struggles of Florence under the Medici family.",
        "era": "Italian Renaissance",
        "template_data": {
            "factions": {
                "medici_family": {"power": 0.9, "influence": 0.8, "leader": "lorenzo"},
                "pazzi_family": {"power": 0.6, "influence": 0.5, "leader": "francesco_pazzi"},
                "papal_supporters": {"power": 0.7, "influence": 0.6, "leader": "pope_sixtus"},
            },
            "resources": {"florins": 3000, "art_commissions": 500, "mercenaries": 400},
            "laws": ["Signoria Decrees"],
            "unrest": 0.4,
            "alliances": {"lorenzo": ["botticelli", "da_vinci"]},
            "current_events": [],
            "locations": {
                "palazzo_vecchio": "The town hall of Florence",
                "duomo": "The majestic Florence Cathedral",
                "medici_bank": "The financial heart of Europe",
            },
            "era": "1492 CE",
        },
    },
    "ancient-egypt": {
        "id": "ancient-egypt",
        "name": "Ancient Egypt",
        "description": "Rule the golden sands and the fertile Nile during the New Kingdom era.",
        "era": "New Kingdom",
        "template_data": {
            "factions": {
                "pharaoh_court": {"power": 1.0, "influence": 0.9, "leader": "tutankhamun"},
                "priests_of_amun": {"power": 0.8, "influence": 0.9, "leader": "high_priest"},
                "military_commanders": {"power": 0.7, "influence": 0.5, "leader": "horemheb"},
            },
            "resources": {"gold": 2500, "grain": 3000, "chariots": 800},
            "laws": ["Ma'at (Divine Order)"],
            "unrest": 0.1,
            "alliances": {"tutankhamun": ["ay", "horemheb"]},
            "current_events": [],
            "locations": {
                "karnak_temple": "The vast temple complex in Thebes",
                "royal_palace": "The pharaoh's opulent residence",
                "nile_river": "The lifeblood of Egypt",
            },
            "era": "1332 BCE",
        },
    },
    "french-revolution": {
        "id": "french-revolution",
        "name": "French Revolution",
        "description": "Survive the radical political and social upheaval that changed France forever.",
        "era": "Age of Revolution",
        "template_data": {
            "factions": {
                "jacobins": {"power": 0.8, "influence": 0.7, "leader": "robespierre"},
                "girondins": {"power": 0.5, "influence": 0.6, "leader": "brissot"},
                "royalists": {"power": 0.3, "influence": 0.4, "leader": "louis_xvi"},
            },
            "resources": {"treasury": 100, "national_guard": 1500, "guillotines": 5},
            "laws": ["Declaration of the Rights of Man"],
            "unrest": 0.9,
            "alliances": {"robespierre": ["danton", "marat"]},
            "current_events": [],
            "locations": {
                "national_assembly": "The meeting place of the revolutionary government",
                "bastille": "The remains of the stormed fortress",
                "versailles": "The former royal palace",
            },
            "era": "1789 CE",
        },
    },
}

class WorldResponse(BaseModel):
    id: str
    name: str
    description: str
    era: str

class WorldInstanceResponse(BaseModel):
    id: str
    world_id: str
    state: dict
    last_active: str

class CreateWorldInstanceRequest(BaseModel):
    user_id: str = "demo-user"

def _world_response(world: World | Dict[str, Any]) -> WorldResponse:
    return WorldResponse(
        id=world["id"] if isinstance(world, dict) else world.id,
        name=world["name"] if isinstance(world, dict) else world.name,
        description=world["description"] if isinstance(world, dict) else world.description,
        era=world["era"] if isinstance(world, dict) else world.era,
    )

def _demo_instance(world_id: str) -> WorldInstanceResponse:
    world = DEMO_WORLDS.get(world_id)
    if not world:
        raise HTTPException(status_code=404, detail="World not found")

    return WorldInstanceResponse(
        id=f"demo-{world_id}-{uuid4()}",
        world_id=world_id,
        state=world["template_data"],
        last_active=datetime.utcnow().isoformat(),
    )

@router.get("/", response_model=List[WorldResponse])
async def get_worlds(db: Optional[Session] = Depends(get_db)):
    """Get all available worlds"""
    if db is None:
        return [_world_response(world) for world in DEMO_WORLDS.values()]

    try:
        worlds = db.query(World).all()
    except SQLAlchemyError:
        return [_world_response(world) for world in DEMO_WORLDS.values()]

    return [_world_response(world) for world in worlds] or [
        _world_response(world) for world in DEMO_WORLDS.values()
    ]

@router.get("/{world_id}", response_model=WorldResponse)
async def get_world(world_id: str, db: Optional[Session] = Depends(get_db)):
    """Get a specific world"""
    if db is None:
        world = DEMO_WORLDS.get(world_id)
        if not world:
            raise HTTPException(status_code=404, detail="World not found")
        return _world_response(world)

    try:
        world = db.query(World).filter(World.id == world_id).first()
    except SQLAlchemyError:
        world = DEMO_WORLDS.get(world_id)

    if not world:
        raise HTTPException(status_code=404, detail="World not found")
    
    return _world_response(world)

@router.post("/{world_id}/instances", response_model=WorldInstanceResponse)
async def create_world_instance(
    world_id: str,
    request: CreateWorldInstanceRequest,
    db: Optional[Session] = Depends(get_db),
):
    """Create a new world instance"""
    if db is None:
        return _demo_instance(world_id)

    try:
        world = db.query(World).filter(World.id == world_id).first()
    except SQLAlchemyError:
        return _demo_instance(world_id)

    if not world:
        demo_world = DEMO_WORLDS.get(world_id)
        if not demo_world:
            raise HTTPException(status_code=404, detail="World not found")
        return _demo_instance(world_id)
    
    instance = WorldInstance(
        id=str(uuid4()),
        world_id=world_id,
        user_id=request.user_id,
        state=world.template_data
    )
    try:
        db.add(instance)
        db.commit()
        db.refresh(instance)
    except SQLAlchemyError:
        db.rollback()
        return _demo_instance(world_id)
    
    return WorldInstanceResponse(
        id=instance.id,
        world_id=instance.world_id,
        state=instance.state,
        last_active=instance.last_active.isoformat()
    )

@router.get("/instances/{instance_id}", response_model=WorldInstanceResponse)
async def get_world_instance(instance_id: str, db: Optional[Session] = Depends(get_db)):
    """Get a world instance"""
    if db is None or instance_id.startswith("demo-"):
        raise HTTPException(status_code=404, detail="World instance not found")

    instance = db.query(WorldInstance).filter(WorldInstance.id == instance_id).first()
    if not instance:
        raise HTTPException(status_code=404, detail="World instance not found")
    
    return WorldInstanceResponse(
        id=instance.id,
        world_id=instance.world_id,
        state=instance.state,
        last_active=instance.last_active.isoformat()
    )


@router.get("/{world_id}/characters", response_model=List[dict])
async def get_world_characters(world_id: str, db: Optional[Session] = Depends(get_db)):
    """Get all characters for a specific world"""
    if db is not None:
        try:
            characters = db.query(Character).filter(Character.world_id == world_id).all()
            if characters:
                return [
                    {
                        "id": c.id,
                        "world_id": c.world_id,
                        "name": c.name,
                        "biography": c.biography,
                        "ideology": c.ideology,
                        "goals": [g.strip() for g in c.goals.split(";") if g.strip()] if c.goals else [],
                        "secrets": c.secrets,
                        "mood": "neutral",
                        "relationships": {}
                    }
                    for c in characters
                ]
        except Exception:
            pass

    # Fallback to DEMO_CHARACTERS
    from simulation.character_manager import DEMO_CHARACTERS
    demo_chars = DEMO_CHARACTERS.get(world_id, [])
    return [
        {
            "id": c["id"],
            "world_id": world_id,
            "name": c["name"],
            "biography": c["biography"],
            "ideology": c["ideology"],
            "goals": [g.strip() for g in c["goals"].split(";") if g.strip()],
            "secrets": c["secrets"],
            "mood": "neutral",
            "relationships": c.get("relationships", {})
        }
        for c in demo_chars
    ]
