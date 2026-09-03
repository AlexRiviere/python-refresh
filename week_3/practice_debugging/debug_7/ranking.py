"""Ranks scored users into engagement tiers."""

TIER_SHARES = [
    ("Platinum", 0.10),
    ("Gold", 0.20),
    ("Silver", 0.30),
    ("Bronze", 0.40),
]


class RankedUser:
    def __init__(self, rank, user_score, tier):
        self.rank = rank
        self.user_id = user_score.user_id
        self.username = user_score.username
        self.total_score = user_score.total_score
        self.event_count = user_score.event_count
        self.category_breakdown = user_score.category_breakdown
        self.tier = tier


def assign_tiers(scores):
    """Sort users by score and split them into exclusive tiers.

    Returns the ranked users plus the minimum score that qualified for
    each tier, so downstream reporting can describe tier cutoffs without
    re-deriving them from the raw scores.
    """
    ordered = sorted(scores.values(), key=lambda s: s.total_score, reverse=True)
    total_users = len(ordered)

    ranked_users = []
    tier_thresholds = {}
    index = 0

    for tier_name, share in TIER_SHARES:
        tier_size = max(1, round(total_users * share))
        tier_slice = ordered[index:index + tier_size]
        if not tier_slice and index < total_users:
            tier_slice = ordered[index:index + 1]

        for user_score in tier_slice:
            rank = len(ranked_users) + 1
            ranked_users.append(RankedUser(rank, user_score, tier_name))

        if tier_slice:
            tier_thresholds[tier_name] = min(u.total_score for u in tier_slice)

        index += len(tier_slice)

    # Anyone left over (rounding) falls into the lowest tier.
    if index < total_users:
        leftover = ordered[index:]
        lowest_tier = TIER_SHARES[-1][0]
        for user_score in leftover:
            rank = len(ranked_users) + 1
            ranked_users.append(RankedUser(rank, user_score, lowest_tier))
        tier_thresholds[lowest_tier] = min(
            tier_thresholds.get(lowest_tier, float("inf")),
            min(u.total_score for u in leftover),
        )

    return ranked_users, tier_thresholds
