import json
import os

class AssessmentConfig:
    def __init__(self, file_path="config.json"):
        self.file_path = file_path
        self.data = self._load_file()

    def _load_file(self):
        """Reads the JSON file and handles missing file errors."""
        if not os.path.exists(self.file_path):
            print(f"❌ Error: The file {self.file_path} was not found.")
            return {}
        
        try:
            with open(self.file_path, "r") as f:
                return json.load(f)
        except json.JSONDecodeError:
            print(f"❌ Error: {self.file_path} contains invalid JSON syntax.")
            return {}

    def get_setting(self, *keys):
        """
        Dynamically navigates through the JSON tree using multiple keys.
        Example: get_setting('scoring_rules', 'technical_weight')
        """
        val = self.data
        for key in keys:
            if isinstance(val, dict):
                val = val.get(key)
            else:
                return None
            if val is None:
                return None
        return val

    def validate_config(self):
        """
        Performs logic checks on the loaded data.
        Ensures weights sum to 100% (1.0).
        """
        # Fetch weights
        tech = self.get_setting("scoring_rules", "technical_weight")
        behav = self.get_setting("scoring_rules", "behavioral_weight")

        # Check if they exist and are numbers
        if tech is None or behav is None:
            print("❌ Validation Error: Scoring weights are missing in the config.")
            return False

        # Ensure they sum to 1.0 (float precision handling)
        if abs((tech + behav) - 1.0) > 1e-9:
            print(f"❌ Validation Error: Weights sum to {tech + behav}, but must be 1.0!")
            return False

        print("✅ Config Validation Successful: Rules are logically sound.")
        return True