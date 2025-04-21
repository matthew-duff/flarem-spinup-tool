import json
import os
import random
from pathlib import Path

class PersonaManager:
    def __init__(self):
        self.personas = {}
        self.fill_personas()
    def fill_personas(self):
        # Get the directory path where personas.py is located
        current_dir = Path(__file__).parent
        personalities_dir = current_dir / "personalities"
        
        # Check if the directory exists
        if not personalities_dir.exists():
            print(f"Warning: Directory {personalities_dir} does not exist")
            return
        
        # Iterate through all JSON files in the directory
        for json_file in personalities_dir.glob("*.json"):
            try:
                with open(json_file, 'r') as f:
                    persona_data = json.load(f)
                    # Use the filename (without .json) as the key
                    key = json_file.stem
                    self.personas[key] = persona_data
            except json.JSONDecodeError as e:
                print(f"Error loading {json_file}: Invalid JSON format - {e}")
            except Exception as e:
                print(f"Error loading {json_file}: {e}")

    def get_persona(self, name):
        return self.personas[name]
        
