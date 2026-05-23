from typing import Dict, Any, List
from pydantic import BaseModel
from db.connection import get_db

class CharacterState(BaseModel):
    id: str
    name: str
    biography: str
    ideology: str
    goals: str
    secrets: str
    emotional_state: str
    trust_levels: Dict[str, float]  # character_id: trust_level
    relationship_graph: Dict[str, str]  # character_id: relationship_type
    short_term_memory: List[str]
    long_term_memory: List[str]

DEMO_CHARACTERS: Dict[str, List[Dict[str, Any]]] = {
    "roman-senate-44bce": [
        {
            "id": "caesar",
            "name": "Julius Caesar",
            "biography": "Roman dictator and general in 44 BCE, balancing reform and military prestige.",
            "ideology": "Centralized reform, clemency, populist legitimacy.",
            "goals": "Secure legacy; reform institutions; retain loyalists.",
            "secrets": "Underestimates senatorial conspiracy.",
            "trust_levels": {"brutus": 0.7, "cicero": 0.4},
            "relationships": {"brutus": "trusted friend", "cicero": "respected rival"}
        },
        {
            "id": "brutus",
            "name": "Marcus Brutus",
            "biography": "Senator and philosopher torn between friendship with Caesar and republican duty.",
            "ideology": "Republican liberty, moral restraint, senatorial dignity.",
            "goals": "Preserve the Republic; avoid tyranny.",
            "secrets": "Privately fears peaceful resistance is failing.",
            "trust_levels": {"caesar": 0.6, "cassius": 0.8},
            "relationships": {"caesar": "close friend", "cassius": "confidant"}
        },
        {
            "id": "cassius",
            "name": "Gaius Cassius",
            "biography": "Senator and general, sharp critic of Caesar's power accumulation.",
            "ideology": "Aristocratic republicanism, tactical conspiracy.",
            "goals": "Build opposition; recruit Brutus; weaken Caesar.",
            "secrets": "Uses Brutus's moral reputation for harsher aims.",
            "trust_levels": {"brutus": 0.8, "caesar": 0.2},
            "relationships": {"brutus": "ally", "caesar": "rival"}
        },
        {
            "id": "antony",
            "name": "Mark Antony",
            "biography": "Caesar's loyal lieutenant, soldier-politician with popular appeal.",
            "ideology": "Personal loyalty, military patronage.",
            "goals": "Protect Caesar; preserve military influence.",
            "secrets": "Willing to turn grief into public force if Caesar falls.",
            "trust_levels": {"caesar": 0.9, "brutus": 0.3},
            "relationships": {"caesar": "loyal general", "brutus": "political rival"}
        },
        {
            "id": "cicero",
            "name": "Marcus Tullius Cicero",
            "biography": "Orator and statesman defending republican norms through rhetoric.",
            "ideology": "Constitutionalism, senatorial procedure.",
            "goals": "Defend legality; restrain extremes.",
            "secrets": "Recognizes his influence is weaker than his language.",
            "trust_levels": {"brutus": 0.7, "caesar": 0.3},
            "relationships": {"brutus": "respected ally", "caesar": "respected rival"}
        }
    ],
    "mughal-court-akbar": [
        {
            "id": "akbar",
            "name": "Emperor Akbar",
            "biography": "Mughal emperor building an expansive, tolerant empire.",
            "ideology": "Imperial sovereignty, religious inquiry, tolerance.",
            "goals": "Stabilize empire; reconcile Hindu-Muslim elites.",
            "secrets": "Tests advisors to learn who serves principles.",
            "trust_levels": {"birbal": 0.9, "man_singh": 0.8},
            "relationships": {"birbal": "trusted friend", "man_singh": "loyal general"}
        },
        {
            "id": "birbal",
            "name": "Birbal",
            "biography": "Court advisor known for wit, persuasion, and closeness to Akbar.",
            "ideology": "Pragmatic wisdom, cultural synthesis, humane governance.",
            "goals": "Advise Akbar; reduce conflicts; expose shallow arguments.",
            "secrets": "Uses humor to say what others cannot safely say.",
            "trust_levels": {"akbar": 0.9, "abul_fazl": 0.7},
            "relationships": {"akbar": "confidant", "abul_fazl": "colleague"}
        },
        {
            "id": "abul_fazl",
            "name": "Abul Fazl",
            "biography": "Scholar and chronicler formulating Akbar's imperial ideology.",
            "ideology": "Rational inquiry, universal tolerance (sulh-i-kul).",
            "goals": "Frame policy; defend tolerance; record imperial legitimacy.",
            "secrets": "Sees historical narrative as an instrument of rule.",
            "trust_levels": {"akbar": 0.8, "birbal": 0.7},
            "relationships": {"akbar": "chronicler", "birbal": "respected colleague"}
        },
        {
            "id": "man_singh",
            "name": "Raja Man Singh",
            "biography": "Rajput noble and military commander allied with Akbar.",
            "ideology": "Honor, martial service, negotiated loyalty.",
            "goals": "Protect Rajput prestige; serve empire; balance alliances.",
            "secrets": "Watches religious debates for threats to Rajput standing.",
            "trust_levels": {"akbar": 0.8},
            "relationships": {"akbar": "general"}
        },
        {
            "id": "conservative_cleric",
            "name": "Sheikh Mubarak",
            "biography": "Orthodox cleric troubled by Akbar's experimental beliefs.",
            "ideology": "Orthodoxy, social discipline.",
            "goals": "Limit heterodoxy; preserve Islamic clergy authority.",
            "secrets": "Fears losing political relevance.",
            "trust_levels": {"akbar": 0.3},
            "relationships": {"akbar": "critic"}
        }
    ],
    "shivaji-maharaj-court": [
        {
            "id": "shivaji",
            "name": "Chhatrapati Shivaji Maharaj",
            "biography": "Founder of the Maratha Empire, genius of guerrilla warfare and progressive administration.",
            "ideology": "Swarajya (self-rule), justice, military organization.",
            "goals": "Establish secure Maratha rule; protect peasants; capture key forts.",
            "secrets": "Has detailed intelligence network reaching deep into Mughal camps.",
            "trust_levels": {"tanaji": 0.9, "baji_prabhu": 0.9},
            "relationships": {"tanaji": "trusted general", "baji_prabhu": "brave commander"}
        },
        {
            "id": "tanaji",
            "name": "Tanaji Malusare",
            "biography": "Legendary Maratha general and childhood friend of Shivaji.",
            "ideology": "Unwavering loyalty, absolute bravery.",
            "goals": "Capture Kondhana fort; serve Swarajya at all costs.",
            "secrets": "Postponed his son's wedding to lead the fort assault.",
            "trust_levels": {"shivaji": 0.95},
            "relationships": {"shivaji": "loyal friend"}
        },
        {
            "id": "baji_prabhu",
            "name": "Baji Prabhu Deshpande",
            "biography": "Maratha commander famous for holding Ghodkhind pass.",
            "ideology": "Self-sacrifice, tactical defense.",
            "goals": "Defend the pass; allow Shivaji to escape safely.",
            "secrets": "Carries injuries from previous battles but refuses to show.",
            "trust_levels": {"shivaji": 0.95},
            "relationships": {"shivaji": "loyal commander"}
        },
        {
            "id": "aurangzeb_envoy",
            "name": "Mughal Envoy",
            "biography": "Diplomat sent by Aurangzeb to negotiate treaty terms.",
            "ideology": "Mughal imperial dominance, administrative submission.",
            "goals": "Force Shivaji to sign treaties; inspect Maratha fort strength.",
            "secrets": "Under instructions to betray Shivaji at first opportunity.",
            "trust_levels": {"shivaji": 0.3},
            "relationships": {"shivaji": "adversary"}
        }
    ],
    "nalanda-university": [
        {
            "id": "silabhadra",
            "name": "Abbot Silabhadra",
            "biography": "Chancellor of Nalanda, master of Yogacara philosophy.",
            "ideology": "Mahayana Buddhism, scholastic inquiry, spiritual discipline.",
            "goals": "Maintain academic standards; guide Xuanzang's studies.",
            "secrets": "Knows Nalanda is entering a golden peak that may be hard to sustain.",
            "trust_levels": {"xuanzang": 0.9, "harsha": 0.8},
            "relationships": {"xuanzang": "disciple", "harsha": "patron"}
        },
        {
            "id": "harsha",
            "name": "Emperor Harsha",
            "biography": "Vardhana Emperor who patronized Nalanda and convened grand debates.",
            "ideology": "Imperial patronage, religious tolerance, welfare.",
            "goals": "Support Nalanda financially; promote inter-faith harmony.",
            "secrets": "Maintains power through extensive charity and alliances.",
            "trust_levels": {"silabhadra": 0.8},
            "relationships": {"silabhadra": "spiritual guide"}
        },
        {
            "id": "xuanzang",
            "name": "Xuanzang",
            "biography": "Chinese pilgrim monk who traveled to India to retrieve Buddhist scriptures.",
            "ideology": "Quest for authentic teachings, Yogacara philosophy.",
            "goals": "Study Sanskrit texts; translate manuscripts to take back to China.",
            "secrets": "Traveled out of China without imperial permission.",
            "trust_levels": {"silabhadra": 0.9},
            "relationships": {"silabhadra": "beloved teacher"}
        }
    ],
    "renaissance-florence": [
        {
            "id": "lorenzo",
            "name": "Lorenzo de' Medici",
            "biography": "De facto ruler of Florence, statesman, patron of Botticelli and Michelangelo.",
            "ideology": "Medicean supremacy, civic humanism, patronage.",
            "goals": "Maintain bank solvency; keep Florence peace; sponsor art.",
            "secrets": "Fears bank reserves are dwindling due to heavy spending.",
            "trust_levels": {"da_vinci": 0.8, "botticelli": 0.8},
            "relationships": {"da_vinci": "commissioned artist", "botticelli": "close friend"}
        },
        {
            "id": "da_vinci",
            "name": "Leonardo da Vinci",
            "biography": "Florentine polymath, scientist, artist, and engineer.",
            "ideology": "Observation of nature, scientific curiosity.",
            "goals": "Design military engines; paint masterpieces; study anatomy.",
            "secrets": "Keeps notebooks containing forbidden anatomical drawings.",
            "trust_levels": {"lorenzo": 0.7},
            "relationships": {"lorenzo": "patron"}
        },
        {
            "id": "francesco_pazzi",
            "name": "Francesco Pazzi",
            "biography": "Florentine banker, bitter rival of the Medici.",
            "ideology": "Anti-Medici republicanism, family honor.",
            "goals": "Overthrow Medici rule; establish Pazzi bank dominance.",
            "secrets": "Plotting physical assassination of Lorenzo and Giuliano.",
            "trust_levels": {"pope_sixtus": 0.9},
            "relationships": {"pope_sixtus": "ally"}
        }
    ],
    "ancient-egypt": [
        {
            "id": "tutankhamun",
            "name": "Tutankhamun",
            "biography": "Young Pharaoh restoring traditional worship of Amun after Akhenaten's heresy.",
            "ideology": "Restoration of Ma'at, traditional polytheism.",
            "goals": "Rebuild temples; consolidate royal authority.",
            "secrets": "Struggles with physical infirmity but conceals it in public.",
            "trust_levels": {"ay": 0.7, "horemheb": 0.8},
            "relationships": {"ay": "advisor", "horemheb": "military general"}
        },
        {
            "id": "ay",
            "name": "Grand Vizier Ay",
            "biography": "Senior administrator who guided the young Pharaoh.",
            "ideology": "Bureaucratic stability, administrative experience.",
            "goals": "Guide Tutankhamun; manage the royal court.",
            "secrets": "Harbors ambitions to succeed the young Pharaoh if he dies heirless.",
            "trust_levels": {"tutankhamun": 0.8},
            "relationships": {"tutankhamun": "ward"}
        },
        {
            "id": "horemheb",
            "name": "General Horemheb",
            "biography": "Commander-in-chief of Egypt's military forces.",
            "ideology": "Military discipline, foreign security.",
            "goals": "Secure borders against Hittites; keep order in Egypt.",
            "secrets": "Distrusts the priests of Amun, believing they extract too much wealth.",
            "trust_levels": {"tutankhamun": 0.85},
            "relationships": {"tutankhamun": "commander"}
        }
    ],
    "french-revolution": [
        {
            "id": "robespierre",
            "name": "Maximilien Robespierre",
            "biography": "Jacobin leader, head of the Committee of Public Safety.",
            "ideology": "Rousseauist virtue, revolutionary terror.",
            "goals": "Eliminate counter-revolutionaries; establish Republic of Virtue.",
            "secrets": "Believes he is surrounded by corruption and treason.",
            "trust_levels": {"danton": 0.4},
            "relationships": {"danton": "former ally"}
        },
        {
            "id": "danton",
            "name": "Georges Danton",
            "biography": "Charismatic orator and early revolutionary leader.",
            "ideology": "Revolutionary pragmatism, moderation.",
            "goals": "Bring stability; end the Reign of Terror.",
            "secrets": "Has taken payments from royalists to keep channels open.",
            "trust_levels": {"robespierre": 0.5},
            "relationships": {"robespierre": "political rival"}
        },
        {
            "id": "louis_xvi",
            "name": "Louis XVI",
            "biography": "Deposed King of France, held prisoner by revolutionaries.",
            "ideology": "Divine right monarchy, reformist conservatism.",
            "goals": "Save his family; restore the monarchy.",
            "secrets": "Corresponded with foreign crowns for intervention.",
            "trust_levels": {},
            "relationships": {}
        }
    ]
}

class CharacterManager:
    def __init__(self):
        self.characters: Dict[str, CharacterState] = {}
        # Load Roman Senate characters by default to maintain compatibility
        self.load_characters_for_world("roman-senate-44bce")

    def load_characters(self, world_instance_id: str):
        """Load character states for a world instance (DB or fallback)"""
        # We can extract the world ID from world_instance_id and load
        if world_instance_id.startswith("demo-"):
            parts = world_instance_id.split("-")
            # demo-{world_id}-{uuid} - uuid4 has 5 components
            world_id = "-".join(parts[1:-5]) if len(parts) > 6 else "-".join(parts[1:-1])
            self.load_characters_for_world(world_id)
        else:
            # Query db for world_instance
            db = get_db()
            if db is not None:
                try:
                    from db.models import WorldInstance
                    instance = db.query(WorldInstance).filter(WorldInstance.id == world_instance_id).first()
                    if instance:
                        self.load_characters_for_world(instance.world_id)
                except Exception:
                    pass
                finally:
                    db.close()

    def load_characters_for_world(self, world_id: str):
        """Load characters for a specific world, trying database then fallback"""
        self.characters = {}
        db = get_db()
        db_chars = []
        if db is not None:
            try:
                from db.models import Character
                db_chars = db.query(Character).filter(Character.world_id == world_id).all()
            except Exception as e:
                print(f"Error loading characters from DB: {e}")
            finally:
                db.close()
                
        if db_chars:
            for c in db_chars:
                self.characters[c.id] = CharacterState(
                    id=c.id,
                    name=c.name,
                    biography=c.biography or "",
                    ideology=c.ideology or "",
                    goals=c.goals or "",
                    secrets=c.secrets or "",
                    emotional_state="neutral",
                    trust_levels={},
                    relationship_graph={},
                    short_term_memory=[],
                    long_term_memory=[]
                )
        else:
            # Fallback to DEMO_CHARACTERS
            if world_id in DEMO_CHARACTERS:
                for c in DEMO_CHARACTERS[world_id]:
                    self.characters[c["id"]] = CharacterState(
                        id=c["id"],
                        name=c["name"],
                        biography=c["biography"],
                        ideology=c["ideology"],
                        goals=c["goals"],
                        secrets=c["secrets"],
                        emotional_state="neutral",
                        trust_levels=c.get("trust_levels", {}),
                        relationship_graph=c.get("relationships", {}),
                        short_term_memory=[],
                        long_term_memory=[]
                    )

    def get_relevant_characters(self, user_action: str, world_state: Dict[str, Any]) -> Dict[str, CharacterState]:
        """Determine which characters should respond based on context"""
        relevant = {}
        for char_id, char in self.characters.items():
            if any(keyword in user_action.lower() for keyword in char.name.lower().split()):
                relevant[char_id] = char
            elif any(faction in world_state.get("factions", {}) for faction in char.goals.lower().split()):
                relevant[char_id] = char
        
        # If no characters match, return all available up to 3
        if not relevant:
            return dict(list(self.characters.items())[:3])
            
        return dict(list(relevant.items())[:3])

    def update_character_state(self, character_id: str, updates: Dict[str, Any]):
        """Update a character's state"""
        if character_id in self.characters:
            for key, value in updates.items():
                if hasattr(self.characters[character_id], key):
                    setattr(self.characters[character_id], key, value)

    def get_character_prompt_data(self, character_id: str) -> Dict[str, Any]:
        """Get data needed for prompt building"""
        if character_id not in self.characters:
            return {}
        
        char = self.characters[character_id]
        return {
            "name": char.name,
            "biography": char.biography,
            "ideology": char.ideology,
            "goals": char.goals,
            "secrets": char.secrets,
            "emotional_state": char.emotional_state,
            "relationships": char.relationship_graph
        }
