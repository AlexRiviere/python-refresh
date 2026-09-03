"""Generates a synthetic user activity event log for the pipeline to process."""

import random

USERNAMES = [
    "arivera", "jkim", "mchen", "sgupta", "dpatel", "lwong", "tnelson", "hokafor",
    "bsilva", "cmurphy", "yzhang", "pmartin", "rjackson", "afischer", "ebrown",
    "nkowalski", "qwilliams", "vrossi", "isantos", "golsen", "wturner", "kbailey",
    "fmoreau", "xhuang", "jortiz", "ldubois", "mnguyen", "opeterson", "raldana",
    "svance", "ubarnes", "cwhitfield", "zkozlov", "ipetrova", "abenali",
]

EVENT_TYPES = ["view", "like", "comment", "follow", "share", "purchase"]

# Roughly how common each event type is relative to the others.
EVENT_WEIGHTS_FOR_SAMPLING = {
    "view": 50,
    "like": 25,
    "comment": 12,
    "follow": 6,
    "share": 5,
    "purchase": 2,
}

TOTAL_DAYS = 45


def generate_events(seed=42, num_users=len(USERNAMES)):
    rng = random.Random(seed)
    users = USERNAMES[:num_users]
    types = list(EVENT_WEIGHTS_FOR_SAMPLING.keys())
    type_weights = list(EVENT_WEIGHTS_FOR_SAMPLING.values())

    events = []
    for user_id, username in enumerate(users, start=1):
        # Some users are far more active than others, like a real app.
        activity_level = rng.choice([rng.randint(5, 20), rng.randint(20, 60), rng.randint(60, 150)])
        for _ in range(activity_level):
            day_offset = rng.randint(0, TOTAL_DAYS - 1)
            event_type = rng.choices(types, weights=type_weights, k=1)[0]
            events.append({
                "user_id": user_id,
                "username": username,
                "event_type": event_type,
                "day_offset": day_offset,
            })

    rng.shuffle(events)
    return events
