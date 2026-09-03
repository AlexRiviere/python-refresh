"""Computes per-user engagement scores from raw activity events."""

from collections import defaultdict

EVENT_WEIGHTS = {
    "view": 1,
    "like": 2,
    "comment": 3,
    "follow": 4,
    "share": 5,
    "purchase": 10,
}


class UserScore:
    def __init__(self, user_id, username):
        self.user_id = user_id
        self.username = username
        self.category_breakdown = defaultdict(int)
        self.event_count = 0

    @property
    def total_score(self):
        return sum(self.category_breakdown.values())


def compute_scores(events):
    """Aggregate raw events into a UserScore per user."""
    scores = {}

    for event in events:
        user_id = event["user_id"]
        if user_id not in scores:
            scores[user_id] = UserScore(user_id, event["username"])

        user_score = scores[user_id]
        weight = EVENT_WEIGHTS.get(event["event_type"], 0)
        user_score.category_breakdown[event["event_type"]] += weight
        user_score.event_count += 1

    return scores
