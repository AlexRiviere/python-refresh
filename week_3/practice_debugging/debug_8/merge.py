"""Merges configuration sources together in priority order.

Priority, lowest to highest: defaults < user config file < environment.
"""


def _coerce(raw_value, reference_value):
    """Coerce a raw environment string to match the type of the existing value."""
    if isinstance(reference_value, bool):
        return raw_value.strip().lower() in ("1", "true", "yes", "on")
    if isinstance(reference_value, int):
        return int(raw_value)
    return raw_value


def merge_defaults_and_user(defaults, user_config):
    merged = {}
    for section, base_values in defaults.items():
        section_values = dict(base_values)
        section_values.update(user_config.get(section, {}))
        merged[section] = section_values
    return merged


def _apply_database_overrides(section_config, env_values):
    """Database settings get explicit handling since each field needs its own coercion."""
    if "host" in env_values:
        section_config["host"] = env_values["host"]
    if "port" in env_values:
        section_config["port"] = int(env_values["port"])
    if "name" in env_values:
        section_config["name"] = env_values["name"]
    if "pool_size" in env_values:
        print("pool size exists?", section_config)
        # section_config.setdefault("pool_size", int(env_values["pool_size"]))
        section_config["pool_size"] = int(env_values["pool_size"]) # I wrote thiss
    if "ssl" in env_values:
        section_config["ssl"] = env_values["ssl"].strip().lower() in ("1", "true", "yes", "on")
    return section_config


def apply_env_overrides(merged, env_overrides):
    for section, env_values in env_overrides.items():
        if section not in merged:
            continue
        if section == "database":
            merged[section] = _apply_database_overrides(merged[section], env_values)
        else:
            section_config = merged[section]
            for key, raw_value in env_values.items():
                if key not in section_config:
                    continue
                section_config[key] = _coerce(raw_value, section_config[key])
    return merged
