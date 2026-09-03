import re

# -------------------------------------------------------
# Problem 1 — string methods
# You have this messy log line as a string.
# Extract and print:
#   - the timestamp
#   - the log level
#   - the message
# Using only split() and strip() — no regex yet.
#
# Expected output:
#   timestamp: 2024-01-15 09:23:11
#   level: ERROR
#   message: disk usage exceeded 90% threshold

# line = "  2024-01-15 09:23:11  |  ERROR  |  disk usage exceeded 90% threshold  "

# list_of_strings = line.split("|")
# list_of_strings_stripped = [part.strip() for part in list_of_strings]
# print(list_of_strings_stripped)
# print(f"timestamp: {list_of_strings_stripped[0]}")
# print(f"level: {list_of_strings_stripped[1]}")
# print(f"message: {list_of_strings_stripped[2]}")



# -------------------------------------------------------
# Problem 2 — join, startswith, endswith
# Given this list of filenames, return only the .json files
# with their full path prepended.
# Expected:
#   /data/config.json
#   /data/users.json

# files = ["config.json", "logs.txt", "users.json", "readme.md", "data.csv"]
# base_path = "/data"

# # your code here (one line using a list comprehension + join or f-string)
# print([base_path + file for file in files if file.endswith(".json")])


#how would I have used join here?

# -------------------------------------------------------
# Problem 3 — real log parsing with split()
# Parse each line in this log file string into a list of dicts
# with keys: timestamp, level, message
# Then print only the ERROR entries.

# raw_logs = """2024-01-15 09:11:00 INFO health check passed
# 2024-01-15 09:12:04 ERROR disk usage at 94%
# 2024-01-15 09:12:50 WARN memory usage at 78%
# 2024-01-15 09:15:22 ERROR connection timeout
# 2024-01-15 09:16:00 INFO backup completed"""

# # your code here
# list_of_logs = raw_logs.split("\n")
# print(list_of_logs)
# logs = []
# for log in list_of_logs:
#     log_split = log.split(" ", 3)
#     # ['2024-01-15', '09:11:00', 'INFO', 'health', 'check', 'passed']
#     logs.append({"timestamp": log_split[0], "level": log_split[2], "message": log_split[3]})


# print(logs)

# got lucky looking at teh docs for split and maxsplit. was going to just split on the space char. that would have left me with some words split up into a list. what would have been the easiest way to combine those into one sentence? 



# -------------------------------------------------------
# Problem 4 — intro to re module
# Use re.findall() to extract all IP addresses from this string.
# An IP is four groups of digits separated by dots.
# Expected: ['192.168.1.1', '10.0.0.254', '172.16.0.1']

text = "Connection from 192.168.1.1 failed. Retry from 10.0.0.254 succeeded. Gateway 172.16.0.1 is unreachable."

# Hint: the pattern for one group of digits is \d+
# your code here

# print(re.findall("\d+\.\d+\.\d+\.\d+", text))


# -------------------------------------------------------
# Problem 5 — end to end
# Write a function parse_log_file(raw_text) that:
# - Takes a multiline log string like raw_logs above
# - Returns a dict with:
#     "total": total line count
#     "by_level": {"INFO": 2, "ERROR": 2, "WARN": 1}  <- counts per level
#     "errors": list of just the error messages (strings only, no timestamps)
# No regex needed — split() is enough.

test = """2024-01-15 09:11:00 INFO health check passed
2024-01-15 09:12:04 ERROR disk usage at 94%
2024-01-15 09:12:50 WARN memory usage at 78%
2024-01-15 09:15:22 ERROR connection timeout
2024-01-15 09:16:00 INFO backup completed"""

def parse_log_file(raw_text):
    report = {
        "total": 0,
        "by_level": {},
        "errors": []
    }
    lines = raw_text.split("\n")
    for line in lines:
        report["total"] += 1
        line_split = line.split(" ", 3)
        if line_split[2] == "ERROR": report["errors"].append(line_split[3])
        if line_split[2] in report["by_level"]:
            report["by_level"][line_split[2]] += 1
        else:
            report["by_level"][line_split[2]] = 1
    return report



print(parse_log_file(test))