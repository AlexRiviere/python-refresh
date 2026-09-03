def format_report(counts):
    lines = []
    for service in sorted(counts):
        severities = counts[service]
        total = sum(severities.values())
        lines.append(f"{service} ({total} events)")
        for severity in sorted(severities):
            count = severities[severity]
            pct = 100 * count / total
            lines.append(f"  {severity:<9} {count:>3}  ({pct:5.1f}%)")
    return "\n".join(lines)
