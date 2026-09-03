class LogEvent:
    def __init__(self, event_id, service, severity, timestamp):
        self.event_id = event_id
        self.service = service
        self.severity = severity
        self.timestamp = timestamp
        self.metadata = None


_PATTERN = [
    ("auth", "info"),
    ("auth", "warning"),
    ("billing", "warning"),
    ("search", "info"),
    ("notifications", "warning"),
    ("auth", "error"),
    ("billing", "info"),
    ("search", "warning"),
    ("auth", "warning"),
    ("billing", "warning"),
    ("notifications", "info"),
    ("search", "error"),
    ("auth", "critical"),
    ("billing", "error"),
    ("notifications", "warning"),
    ("search", "info"),
    ("auth", "warning"),
    ("billing", "critical"),
    ("notifications", "error"),
    ("search", "warning"),
]


def generate_events():
    events = []
    event_id = 0
    timestamp = 1_700_000_000
    for service, severity in _PATTERN * 2:
        events.append(LogEvent(event_id, service, severity, timestamp))
        event_id += 1
        timestamp += 3
    return events
