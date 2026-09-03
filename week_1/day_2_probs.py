import json

# -------------------------------------------------------
# Problem 1 — sorted() + lambda
# Sort this list of dicts by age, youngest first.
# Then print each person's name and age on one line.

people = [
    {"name": "James", "age": 45},
    {"name": "Sofia", "age": 29},
    {"name": "Alex", "age": 32},
    {"name": "Maria", "age": 27},
]

people.sort(key= lambda person: person["age"])

for person in people:
    print(f"{person["name"]} {person["age"]}")

# -------------------------------------------------------
# Problem 2 — nested dicts
# Print each person's name and their city.
# Then print the total number of skills across all people.

data = {
    "alice": {"city": "New York", "skills": ["python", "sql", "docker"]},
    "bob":   {"city": "Austin",   "skills": ["javascript", "react"]},
    "carol": {"city": "Miami",    "skills": ["python", "aws", "terraform", "go"]},
}
print(sum(len(v["skills"]) for k, v in data.items()))
num_skills = 0
for name, info_dict in data.items():
    print(f"{name} {info_dict["city"]}")
    num_skills += len(info_dict["skills"])

print(num_skills)

# -------------------------------------------------------
# Problem 3 — JSON parsing
# Parse this JSON string into a Python dict.
# Print the server name, status, and how many errors occurred.

raw = '{"server": "prod-api-01", "status": "degraded", "metrics": {"requests": 5420, "errors": 37, "latency_ms": 842}}'

error_log = json.loads(raw)
print(f"{error_log["server"]}, {error_log["status"]}, {error_log["metrics"]["errors"]}")

# -------------------------------------------------------
# Problem 4 — filter + sort + format (combo)
# Keep only ERROR entries, sort by timestamp, print formatted as:
# [ERROR] 09:12:04 — disk usage at 94%

logs = [
    {"level": "INFO",  "timestamp": "09:11:00", "message": "health check passed"},
    {"level": "ERROR", "timestamp": "09:15:22", "message": "connection timeout"},
    {"level": "WARN",  "timestamp": "09:12:50", "message": "memory usage at 78%"},
    {"level": "ERROR", "timestamp": "09:12:04", "message": "disk usage at 94%"},
    {"level": "INFO",  "timestamp": "09:16:00", "message": "backup completed"},
    {"level": "ERROR", "timestamp": "09:18:45", "message": "database unreachable"},
]

logs = [log for log in logs if log["level"] == "ERROR"]
logs.sort(key= lambda log: log["timestamp"])
print(logs)
for log in logs:
    print(f"[{log["level"]}] {log["timestamp"]} - {log["message"]}")


# -------------------------------------------------------
# Problem 5 — build and serialize JSON
# Write a function build_report(logs) that returns a dict with:
#   "total": total log count
#   "errors": count of ERROR entries
#   "warnings": count of WARN entries
#   "error_messages": list of messages from ERROR entries only
# Then convert to a JSON string and print it.

logs = [
    {"level": "INFO",  "timestamp": "09:11:00", "message": "health check passed"},
    {"level": "ERROR", "timestamp": "09:15:22", "message": "connection timeout"},
    {"level": "WARN",  "timestamp": "09:12:50", "message": "memory usage at 78%"},
    {"level": "ERROR", "timestamp": "09:12:04", "message": "disk usage at 94%"},
    {"level": "INFO",  "timestamp": "09:16:00", "message": "backup completed"},
    {"level": "ERROR", "timestamp": "09:18:45", "message": "database unreachable"},
]

def build_report(log_list):
    report = {
        "total":0,
        "errors":0,
        "warnings":0,
        "error_messages":[log["message"] for log in log_list if log["level"] == "ERROR"],
    }
    for log in log_list:
        report["total"] += 1
        if log["level"] == "ERROR": 
            report["errors"] += 1
            # report["error_messages"].append(log["message"])
        if log["level"] == "WARN": report["warnings"] += 1 
        
    return report

print(build_report(logs))