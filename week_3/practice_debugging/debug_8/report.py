"""Resolves the final application configuration and prints a settings report.

Run with: python report.py
"""

import os

from defaults import DEFAULT_CONFIG
from sources import load_user_config, load_env_overrides
from merge import merge_defaults_and_user, apply_env_overrides


def _seed_environment():
    """Simulate the environment variables a deployment would set."""
    os.environ["APP_SERVER_PORT"] = "8080"
    os.environ["APP_SERVER_DEBUG"] = "false"
    os.environ["APP_DATABASE_HOST"] = "prod-db.internal"
    os.environ["APP_DATABASE_POOL_SIZE"] = "50"
    os.environ["APP_DATABASE_SSL"] = "true"
    os.environ["APP_LOGGING_LEVEL"] = "ERROR"
    os.environ["APP_FEATURES_RATE_LIMITING"] = "false"


def validate_config(config):
    errors = []
    for section in ("server", "database", "logging", "features"):
        if section not in config:
            errors.append(f"missing section: {section}")
            continue
        for key, value in config[section].items():
            if value is None:
                errors.append(f"{section}.{key} is not set")

    if not (1 <= config["server"]["port"] <= 65535):
        errors.append("server.port out of range")
    if not (1 <= config["database"]["pool_size"] <= 200):
        errors.append("database.pool_size out of range")

    return errors


def print_report(config):
    print("Resolved Configuration")
    print("=" * 40)
    for section in ("server", "database", "logging", "features"):
        print(f"\n[{section}]")
        for key, value in config[section].items():
            print(f"  {key:<15} = {value!r}")


def main():
    _seed_environment()

    defaults = DEFAULT_CONFIG
    user_config = load_user_config()
    env_overrides = load_env_overrides()

    merged = merge_defaults_and_user(defaults, user_config)
    resolved = apply_env_overrides(merged, env_overrides)

    errors = validate_config(resolved)
    if errors:
        print("Configuration validation failed:")
        for error in errors:
            print(f"  - {error}")
        return

    print_report(resolved)


if __name__ == "__main__":
    main()
