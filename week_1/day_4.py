import json

# -------------------------------------------------------
# Problem 1 — write then read
# Write a function save_users(users, filename) that saves
# a list of dicts to a JSON file.
# Then write load_users(filename) that reads it back.
# Test by saving and reloading this list and printing the result.

# users = [
#     {"name": "Alex", "age": 33},
#     {"name": "Maria", "age": 27},
# ]

# def save_users(users, filename):
#     with open(filename, "w") as f:
#         f.write(str(users))

# save_users(users, "test.txt")

# def load_users(filename):
#     with open(filename, "r") as f:
#         print(f.read())
# load_users("test.txt")

# -------------------------------------------------------
# Problem 2 — file + error handling combined
# Write a function safe_load(filename) that:
# - Tries to open and parse a JSON file
# - If the file doesn't exist, prints "file not found" and returns None
# - If the file exists but isn't valid JSON, prints "invalid JSON" and returns None
# - Otherwise returns the parsed data
# Test with a real file, a fake filename, and a file you create
# with just the text "not json" inside.

def safe_load(filename):
    try:
        with open(filename, "r") as f:
            print(json.load(f))
    except FileNotFoundError:
        print("file not found")
    except json.decoder.JSONDecodeError:
        print("this is not valid json")

safe_load("doesntexist.txt")
safe_load("notvaljson.txt")
safe_load("test.json")

# -------------------------------------------------------
# Problem 3 — transform and save
# Write a function process_logs(input_file, output_file) that:
# - Reads a JSON file containing a list of log dicts (use the logs
#   from yesterday — write them to a file first)
# - Filters to only ERROR entries
# - Adds a new key "flagged": True to each one
# - Writes the filtered + modified list to the output file
# - Prints how many errors were written

logs = [
    {"level": "INFO",  "timestamp": "09:11:00", "message": "health check passed"},
    {"level": "ERROR", "timestamp": "09:15:22", "message": "connection timeout"},
    {"level": "WARN",  "timestamp": "09:12:50", "message": "memory usage at 78%"},
    {"level": "ERROR", "timestamp": "09:12:04", "message": "disk usage at 94%"},
    {"level": "INFO",  "timestamp": "09:16:00", "message": "backup completed"},
    {"level": "ERROR", "timestamp": "09:18:45", "message": "database unreachable"},
]

def process_logs(input_file, output_file):
    with open(input_file, "r") as f:
        all_logs = json.load(f)
        error_logs = [log for log in all_logs if log["level"] == "ERROR"]
        for log in error_logs:
                log["flagged"] = True
        with open(output_file, "w") as outf:
             json.dump(error_logs, outf)
             print(len(error_logs))

process_logs("logs_file.json", "error_file.json")

# -------------------------------------------------------
# Problem 4 — read a text file line by line
# Create a text file called "names.txt" with one name per line
# (just type 5 names in and save it manually).
# Write a function read_names(filename) that:
# - Reads the file line by line
# - Strips whitespace from each line
# - Skips any empty lines
# - Returns a list of names in uppercase
# Wrap in try/except for missing file.

# def read_names(filename):
#     result = []
#     try:
#         with open(filename, "r") as f:
#             for line in f:
#                 result.append(line.strip())
#     except FileNotFoundError:
#             print("file not found")
#             return
#     return [line for line in result if len(line) > 1]

# print(read_names("nameszs.txt"))

# -------------------------------------------------------
# Problem 5 — end to end
# Write a function log_report(input_file, output_file) that:
# - Loads logs from a JSON file
# - Builds the same report dict from yesterday:
#     total, errors, warnings, error_messages
# - Saves the report as JSON to the output file
# - Returns the report dict
# Use safe error handling throughout — bad file, bad JSON, missing keys.

def log_report(input_file, output_file):
    try:
        report = {
            "total": 0,
            "errors": 0,
            "warnings": 0,
            "error_messages": []
        }
        with open(input_file, "r") as f:
            logs = json.load(f)
            for log in logs:
                report["total"] += 1
                if log["level"] == "ERROR":
                    report["errors"] += 1
                    report["error_messages"].append(log["message"])
                if log["level"] == "WARN": report["warnings"] += 1
            with open(output_file, "w") as of:
                    json.dump(report, of)
        return report
    except FileNotFoundError:
         print("file not found")
    except json.decoder.JSONDecodeError:
        print("this is not valid json")

print("problem 5")
print(log_report("logs_file.json", "logs_report.json"))