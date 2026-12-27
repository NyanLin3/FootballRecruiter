"""Loads config/prediction.yaml. Paths resolve from the repo root, not the working directory."""
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_PATH = ROOT / "config" / "prediction.yaml"


def load_config(path=None):
    with open(path or DEFAULT_PATH) as f:
        return yaml.safe_load(f)
