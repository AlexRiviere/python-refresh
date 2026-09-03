"""Builds the engagement leaderboard report.

Run with: python report.py
"""

from data_generator import generate_events
from scoring import compute_scores
from ranking import assign_tiers, TIER_SHARES


def print_leaderboard(ranked_users, limit=15):
    print(f"{'Rank':<5}{'User':<14}{'Tier':<10}{'Score':>7}{'Events':>8}")
    print("-" * 44)
    for user in ranked_users[:limit]:
        print(f"{user.rank:<5}{user.username:<14}{user.tier:<10}{user.total_score:>7}{user.event_count:>8}")


def print_summary(events, ranked_users):
    total_score = sum(u.total_score for u in ranked_users)
    print("\nSummary")
    print("-" * 44)
    print(f"Total users ranked : {len(ranked_users)}")
    print(f"Total events processed : {len(events)}")
    print(f"Combined engagement score : {total_score}")

from collections import Counter
def print_tier_distribution(ranked_users, tier_thresholds):
    """Show how many users qualify for each tier's score threshold."""
    print("\nTier Distribution")
    print("-" * 44)
    counts = Counter(u.tier for u in ranked_users)
    print(counts)
    # print(tier_thresholds) {'Platinum': 286, 'Gold': 135, 'Silver': 53, 'Bronze': 11}
    for index, (tier_name, _) in enumerate(TIER_SHARES):
        min_score = tier_thresholds.get(tier_name)
        if index - 1 < 0:
            max_score = None
        else:
            max_score = tier_thresholds.get(TIER_SHARES[index - 1][0])
        # need to sandwich this so 
            # get max score
                # get previous tier name if exists
                # use tier_thresholds to get score
            # change qualifying logic so that we are getting the users above a min and below a max
        if min_score is None:
            continue
        # print(ranked_users[0].total_score)
        # print("min score", min_score)
        if max_score:
            qualifying = sum(1 for u in ranked_users if u.total_score >= min_score and u.total_score < max_score)
        else:
            qualifying = sum(1 for u in ranked_users if u.total_score >= min_score)
        print(f"{tier_name:<10} min score {min_score:>5}  ->  {qualifying:>3} users")


def main():
    events = generate_events()
    scores = compute_scores(events)
    ranked_users, tier_thresholds = assign_tiers(scores)

    print("User Engagement Leaderboard")
    print("=" * 44)
    print_leaderboard(ranked_users)
    print_tier_distribution(ranked_users, tier_thresholds)
    print_summary(events, ranked_users)


if __name__ == "__main__":
    main()
