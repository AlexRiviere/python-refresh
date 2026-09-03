from catalog import get_service_info


def enrich(event):
    event.metadata = get_service_info(event.service)
    return event


def enrich_batch(events):
    return [enrich(event) for event in events]
