from events import generate_events
from enrichment import enrich_batch
from aggregator import aggregate
from report import format_report


def main():
    events = generate_events()
    enrich_batch(events)
    counts = aggregate(events)
    print(format_report(counts))


if __name__ == "__main__":
    main()
