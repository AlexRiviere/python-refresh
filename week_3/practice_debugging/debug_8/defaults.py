"""Baseline configuration values, used when no other source overrides them."""

DEFAULT_CONFIG = {
    "server": {
        "host": "127.0.0.1",
        "port": 8000,
        "workers": 2,
        "debug": True,
    },
    "database": {
        "host": "localhost",
        "port": 5432,
        "name": "app_dev",
        "pool_size": 5,
        "ssl": False,
    },
    "logging": {
        "level": "INFO",
        "format": "text",
        "retention_days": 7,
    },
    "features": {
        "dark_mode": False,
        "beta_search": False,
        "rate_limiting": True,
    },
}
