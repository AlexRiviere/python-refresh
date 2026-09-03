"""Loads configuration overrides from the user config file and the environment."""

import json
import os
from pathlib import Path

CONFIG_FILE = Path(__file__).parent / "config.json"
ENV_PREFIX = "APP_"


def load_user_config():
    with open(CONFIG_FILE) as f:
        return json.load(f)


def load_env_overrides():
    """Collect APP_<SECTION>_<KEY> environment variables into a nested dict."""
    overrides = {}
    for name, value in os.environ.items():
        if not name.startswith(ENV_PREFIX):
            continue
        parts = name[len(ENV_PREFIX):].lower().split("_", 1)
        if len(parts) != 2:
            continue
        section, key = parts
        overrides.setdefault(section, {})[key] = value
    return overrides
