def aggregate(events):
    counts = {}
    for event in events:
        severity = event.severity
        info = event.metadata

        if info.get("tier") == "critical" and severity == "warning" and not info.get("escalated"):
            severity = "error"
            info["escalated"] = True # here is the problem
            print(event.__dict__)
        service_counts = counts.setdefault(event.service, {})
        service_counts[severity] = service_counts.get(severity, 0) + 1

    return counts
