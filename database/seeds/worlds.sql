-- Insert Roman Senate world
INSERT INTO worlds (id, name, description, era, template_data) VALUES
('roman-senate-44bce', 'Roman Senate (44 BCE)', 'Experience the political intrigue of Rome on the eve of Caesar''s assassination', 'Ancient Rome',
'{
  "factions": {
    "populares": {"power": 0.6, "influence": 0.7, "leader": "caesar"},
    "optimates": {"power": 0.4, "influence": 0.5, "leader": "cicero"},
    "military": {"power": 0.8, "influence": 0.3, "leader": "antony"}
  },
  "resources": {"wealth": 1000, "military": 500, "political_capital": 300},
  "laws": ["Lex Gabinia", "Lex Manilia"],
  "unrest": 0.3,
  "alliances": {"caesar": ["antony"], "brutus": ["cassius"]},
  "current_events": [],
  "locations": {
    "senate_house": "The Curia Julia in the Roman Forum",
    "caesar_palace": "Caesar''s residence on the Palatine Hill",
    "tiber_river": "The Tiber River flowing through Rome"
  },
  "era": "44 BCE"
}');

-- Insert Mughal Court world
INSERT INTO worlds (id, name, description, era, template_data) VALUES
('mughal-court-akbar', 'Mughal Court (Akbar Era)', 'Navigate the sophisticated court politics of Emperor Akbar''s reign', 'Mughal India',
'{
  "factions": {
    "imperial_court": {"power": 0.9, "influence": 0.8, "leader": "akbar"},
    "orthodox_muslims": {"power": 0.3, "influence": 0.4, "leader": "conservative_cleric"},
    "rajput_allies": {"power": 0.5, "influence": 0.6, "leader": "man_singh"}
  },
  "resources": {"treasury": 2000, "army": 800, "navy": 100},
  "laws": ["Din-i-Ilahi", "Mansabdari System"],
  "unrest": 0.2,
  "alliances": {"akbar": ["birbal", "man_singh"]},
  "current_events": [],
  "locations": {
    "red_fort": "The magnificent Red Fort in Delhi",
    "diwan_i_aam": "Hall of Public Audience",
    "fatehpur_sikri": "Akbar''s new capital city"
  },
  "era": "1560 CE"
}')
ON CONFLICT (id) DO NOTHING;
