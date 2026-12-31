import json
import os
from datetime import datetime
from pathlib import Path


class SaveManager:
    def __init__(self, save_dir=None):
        project_root = Path(__file__).resolve().parents[2]
        self.save_dir = Path(save_dir) if save_dir else project_root / "saves"
        self.save_dir.mkdir(parents=True, exist_ok=True)

    def list_saves(self):
        filenames = [
            filename for filename in os.listdir(self.save_dir)
            if filename.endswith(".json")
        ]
        return sorted(
            filenames,
            key=lambda filename: os.path.getmtime(self.save_dir / filename),
            reverse=True,
        )

    def new_slot(self):
        existing = set(self.list_saves())
        slot_number = 1
        while f"save_{slot_number}.json" in existing:
            slot_number += 1
        return f"save_{slot_number}.json"

    def save(self, filename, payload):
        path = self.save_dir / filename
        data = dict(payload)
        data["saved_at"] = datetime.now().astimezone().isoformat(timespec="seconds")
        temporary_path = Path(str(path) + ".tmp")
        with open(temporary_path, "w", encoding="utf-8") as save_file:
            json.dump(data, save_file, indent=2)
        os.replace(temporary_path, path)

    def load(self, filename):
        if filename not in self.list_saves():
            raise FileNotFoundError(filename)
        path = self.save_dir / filename
        with open(path, "r", encoding="utf-8") as save_file:
            return json.load(save_file)
