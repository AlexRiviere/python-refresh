# Warm-up first (10 min, no looking anything up). Write a function that takes a multiline log string, parses it, and returns only the ERROR messages as a list. You've done this — do it from memory.

# raw_logs = """2024-01-15 09:11:00 INFO health check passed
# 2024-01-15 09:12:04 ERROR disk usage at 94%
# 2024-01-15 09:12:50 WARN memory usage at 78%
# 2024-01-15 09:15:22 ERROR connection timeout
# 2024-01-15 09:16:00 INFO backup completed"""

# def parse_error_logs(logs):
#     list_of_logs = raw_logs.split("\n")
#     error_messages = []
#     for log in list_of_logs:
#         log_in_parts = log.split(" ", 3)
#         if log_in_parts[2] == "ERROR": error_messages.append(log_in_parts[3])
#     return error_messages

# print(parse_error_logs(raw_logs))



import requests
import json
from requests.exceptions import HTTPError, Timeout

# -------------------------------------------------------
# Problem 1 — basic GET request
# Hit this free weather API and print the current temperature
# in Buenos Aires (latitude -34.6, longitude -58.4).
# URL: https://api.open-meteo.com/v1/forecast
# Params: latitude=-34.6, longitude=-58.4, current=temperature_2m
#
# Print: "Current temp in Buenos Aires: 18.2°C"
# (the value will vary — just extract and print it)

# your code here
# response = requests.get("https://api.open-meteo.com/v1/forecast", params={"latitude":-34.6, "longitude":-58.4, "current": "temperature_2m"})

# contents = response.json()
# print(f"The current temp in Buenos Aires is {contents["current"]["temperature_2m"]}")


# -------------------------------------------------------
# Problem 2 — status codes and error handling
# Write a function safe_get(url, params=None) that:
# - Makes a GET request
# - If status code is 200, returns the parsed JSON
# - If status code is anything else, prints "request failed: {status_code}"
#   and returns None
# - If the request times out (use timeout=5), prints "request timed out"
#   and returns None
# - If any other exception occurs, prints "request error: {e}" and returns None
#
# Test it with the Open-Meteo URL from Problem 1 (should succeed)
# and with "https://httpbin.org/status/404" (should fail with 404)

# # your code here
# def safe_url(url, parameters={}):
#     try:
#         response = requests.get(url, params=parameters, timeout=5)
#         response.raise_for_status()
#         return response.json()
#     except HTTPError as http_error:
#         print(f"request failed: {http_error}")
#     except Timeout as timeout:
#         print(f"request timed out")
#     except Exception as e:
#         print(f"request error: {e}")
    

# print(safe_url("https://httpbin.org/status/404"))
# print(safe_url("https://api.open-meteo.com/v1/forecast", parameters={"latitude":-34.6, "longitude":-58.4, "current": "temperature_2m"}))

# -------------------------------------------------------
# Problem 3 — parsing a real response
# Use the GitHub API (no auth needed) to get info about a public repo.
# URL: https://api.github.com/repos/anthropics/anthropic-sdk-python
#
# Print:
#   Name: anthropic-sdk-python
#   Stars: 1234
#   Open issues: 56
#   Language: Python
#   Last updated: 2024-01-15T09:23:11Z

# # your code here
# response = requests.get("https://api.github.com/repos/anthropics/anthropic-sdk-python")
# response_dict = response.json()
# print(f"""
# Name: {response_dict["name"]}
# Stars: {response_dict["stargazers_count"]}
# Open Issues: {response_dict["open_issues"]}
# Language: {response_dict["language"]}
# Last updated: {response_dict["updated_at"]}
# """)

# {'id': 590187800, 'node_id': 'R_kgDOIy2NGA', 'name': 'anthropic-sdk-python', 'full_name': 'anthropics/anthropic-sdk-python', 'private': False, 'owner': {'login': 'anthropics', 'id': 76263028, 'node_id': 'MDEyOk9yZ2FuaXphdGlvbjc2MjYzMDI4', 'avatar_url': 'https://avatars.githubusercontent.com/u/76263028?v=4', 'gravatar_id': '', 'url': 'https://api.github.com/users/anthropics', 'html_url': 'https://github.com/anthropics', 'followers_url': 'https://api.github.com/users/anthropics/followers', 'following_url': 'https://api.github.com/users/anthropics/following{/other_user}', 'gists_url': 'https://api.github.com/users/anthropics/gists{/gist_id}', 'starred_url': 'https://api.github.com/users/anthropics/starred{/owner}{/repo}', 'subscriptions_url': 'https://api.github.com/users/anthropics/subscriptions', 'organizations_url': 'https://api.github.com/users/anthropics/orgs', 'repos_url': 'https://api.github.com/users/anthropics/repos', 'events_url': 'https://api.github.com/users/anthropics/events{/privacy}', 'received_events_url': 'https://api.github.com/users/anthropics/received_events', 'type': 'Organization', 'user_view_type': 'public', 'site_admin': False}, 'html_url': 'https://github.com/anthropics/anthropic-sdk-python', 'description': None, 'fork': False, 'url': 'https://api.github.com/repos/anthropics/anthropic-sdk-python', 'forks_url': 'https://api.github.com/repos/anthropics/anthropic-sdk-python/forks', 'keys_url': 'https://api.github.com/repos/anthropics/anthropic-sdk-python/keys{/key_id}', 'collaborators_url': 'https://api.github.com/repos/anthropics/anthropic-sdk-python/collaborators{/collaborator}', 'teams_url': 'https://api.github.com/repos/anthropics/anthropic-sdk-python/teams', 'hooks_url': 'https://api.github.com/repos/anthropics/anthropic-sdk-python/hooks', 'issue_events_url': 'https://api.github.com/repos/anthropics/anthropic-sdk-python/issues/events{/number}', 'events_url': 'https://api.github.com/repos/anthropics/anthropic-sdk-python/events', 'assignees_url': 'https://api.github.com/repos/anthropics/anthropic-sdk-python/assignees{/user}', 'branches_url': 'https://api.github.com/repos/anthropics/anthropic-sdk-python/branches{/branch}', 'tags_url': 'https://api.github.com/repos/anthropics/anthropic-sdk-python/tags', 'blobs_url': 'https://api.github.com/repos/anthropics/anthropic-sdk-python/git/blobs{/sha}', 'git_tags_url': 'https://api.github.com/repos/anthropics/anthropic-sdk-python/git/tags{/sha}', 'git_refs_url': 'https://api.github.com/repos/anthropics/anthropic-sdk-python/git/refs{/sha}', 'trees_url': 'https://api.github.com/repos/anthropics/anthropic-sdk-python/git/trees{/sha}', 'statuses_url': 'https://api.github.com/repos/anthropics/anthropic-sdk-python/statuses/{sha}', 'languages_url': 'https://api.github.com/repos/anthropics/anthropic-sdk-python/languages', 'stargazers_url': 'https://api.github.com/repos/anthropics/anthropic-sdk-python/stargazers', 'contributors_url': 'https://api.github.com/repos/anthropics/anthropic-sdk-python/contributors', 'subscribers_url': 'https://api.github.com/repos/anthropics/anthropic-sdk-python/subscribers', 'subscription_url': 'https://api.github.com/repos/anthropics/anthropic-sdk-python/subscription', 'commits_url': 'https://api.github.com/repos/anthropics/anthropic-sdk-python/commits{/sha}', 'git_commits_url': 'https://api.github.com/repos/anthropics/anthropic-sdk-python/git/commits{/sha}', 'comments_url': 'https://api.github.com/repos/anthropics/anthropic-sdk-python/comments{/number}', 'issue_comment_url': 'https://api.github.com/repos/anthropics/anthropic-sdk-python/issues/comments{/number}', 'contents_url': 'https://api.github.com/repos/anthropics/anthropic-sdk-python/contents/{+path}', 'compare_url': 'https://api.github.com/repos/anthropics/anthropic-sdk-python/compare/{base}...{head}', 'merges_url': 'https://api.github.com/repos/anthropics/anthropic-sdk-python/merges', 'archive_url': 'https://api.github.com/repos/anthropics/anthropic-sdk-python/{archive_format}{/ref}', 'downloads_url': 'https://api.github.com/repos/anthropics/anthropic-sdk-python/downloads', 'issues_url': 'https://api.github.com/repos/anthropics/anthropic-sdk-python/issues{/number}', 'pulls_url': 'https://api.github.com/repos/anthropics/anthropic-sdk-python/pulls{/number}', 'milestones_url': 'https://api.github.com/repos/anthropics/anthropic-sdk-python/milestones{/number}', 'notifications_url': 'https://api.github.com/repos/anthropics/anthropic-sdk-python/notifications{?since,all,participating}', 'labels_url': 'https://api.github.com/repos/anthropics/anthropic-sdk-python/labels{/name}', 'releases_url': 'https://api.github.com/repos/anthropics/anthropic-sdk-python/releases{/id}', 'deployments_url': 'https://api.github.com/repos/anthropics/anthropic-sdk-python/deployments', 'created_at': '2023-01-17T20:57:10Z', 'updated_at': '2026-08-16T16:29:33Z', 'pushed_at': '2026-08-15T13:47:38Z', 'git_url': 'git://github.com/anthropics/anthropic-sdk-python.git', 'ssh_url': 'git@github.com:anthropics/anthropic-sdk-python.git', 'clone_url': 'https://github.com/anthropics/anthropic-sdk-python.git', 'svn_url': 'https://github.com/anthropics/anthropic-sdk-python', 'homepage': None, 'size': 7014, 'stargazers_count': 3824, 'watchers_count': 3824, 'language': 'Python', 'has_issues': True, 'has_projects': False, 'has_downloads': False, 'has_wiki': False, 'has_pages': False, 'has_discussions': True, 'forks_count': 809, 'mirror_url': None, 'archived': False, 'disabled': False, 'open_issues_count': 163, 'license': {'key': 'mit', 'name': 'MIT License', 'spdx_id': 'MIT', 'url': 'https://api.github.com/licenses/mit', 'node_id': 'MDc6TGljZW5zZTEz'}, 'allow_forking': True, 'is_template': False, 'web_commit_signoff_required': False, 'has_pull_requests': True, 'pull_request_creation_policy': 'all', 'topics': [], 'visibility': 'public', 'forks': 809, 'open_issues': 163, 'watchers': 3824, 'default_branch': 'main', 'temp_clone_token': None, 'custom_properties': {'agent_approval_check_repo_local': 'false', 'allow_coworker_prs': 'false', 'is_vendor_fork': 'false', 'repo_protection_L2': 'enable', 'repo_protection_L3': 'disable', 'repo_protection_L3_KIKD': 'disable', 'repo_protection_L3_no_signing': 'enable', 'sast-exempted': 'true'}, 'organization': {'login': 'anthropics', 'id': 76263028, 'node_id': 'MDEyOk9yZ2FuaXphdGlvbjc2MjYzMDI4', 'avatar_url': 'https://avatars.githubusercontent.com/u/76263028?v=4', 'gravatar_id': '', 'url': 'https://api.github.com/users/anthropics', 'html_url': 'https://github.com/anthropics', 'followers_url': 'https://api.github.com/users/anthropics/followers', 'following_url': 'https://api.github.com/users/anthropics/following{/other_user}', 'gists_url': 'https://api.github.com/users/anthropics/gists{/gist_id}', 'starred_url': 'https://api.github.com/users/anthropics/starred{/owner}{/repo}', 'subscriptions_url': 'https://api.github.com/users/anthropics/subscriptions', 'organizations_url': 'https://api.github.com/users/anthropics/orgs', 'repos_url': 'https://api.github.com/users/anthropics/repos', 'events_url': 'https://api.github.com/users/anthropics/events{/privacy}', 'received_events_url': 'https://api.github.com/users/anthropics/received_events', 'type': 'Organization', 'user_view_type': 'public', 'site_admin': False}, 'network_count': 809, 'subscribers_count': 181}

# -------------------------------------------------------
# Problem 4 — multiple requests + combining data
# Write a function get_weather(cities) that takes a list of
# city dicts with lat/lon, hits Open-Meteo for each one,
# and returns a list of results sorted by temperature, coldest first.
#
# Input:
cities = [
    {"name": "Buenos Aires", "lat": -34.6, "lon": -58.4},
    {"name": "San Jose",     "lat":  9.9,  "lon": -84.1},
    {"name": "New York",     "lat": 40.7,  "lon": -74.0},
    {"name": "London",       "lat": 51.5,  "lon": -0.1},
]
# Expected output (temps will vary):
#   [{"name": "London", "temp": 12.1}, {"name": "New York", ...}, ...]

# URL: https://api.open-meteo.com/v1/forecast
# Params: latitude=-34.6, longitude=-58.4, current=temperature_2m

# # your code here
# def get_weather(cities_list):
#     cities_with_temps = []
#     for city in cities_list:
#         response = requests.get("https://api.open-meteo.com/v1/forecast", params={"latitude":city["lat"], "longitude":city["lon"], "current": "temperature_2m"})
#         response_dict = response.json()
#         cities_with_temps.append({"name": city["name"], "temp": response_dict["current"]["temperature_2m"]})
#     cities_with_temps_sorted = sorted(cities_with_temps, key= lambda c: c["temp"])
#     return cities_with_temps_sorted

# print(get_weather(cities))


# -------------------------------------------------------
# Problem 5 — end to end
# Write a function repo_report(usernames) that:
# - Takes a list of GitHub usernames
# - For each user, hits https://api.github.com/users/{username}
# - Builds a list of dicts with: name, public_repos, followers
# - Sorts by followers descending
# - Returns the list
# Use your safe_get function from Problem 2.
# Test with: ["anthropics", "openai", "mistralai"]

# your code here
def safe_url(url, parameters={}):
    try:
        response = requests.get(url, params=parameters, timeout=5)
        response.raise_for_status()
        return response.json()
    except HTTPError as http_error:
        print(f"request failed: {http_error}")
    except Timeout as timeout:
        print(f"request timed out")
    except Exception as e:
        print(f"request error: {e}")

def repo_report(usernames):
    report = []
    for username in usernames:
        repo_info = safe_url(f"https://api.github.com/users/{username}")
        report.append({"name": username, "public_repos": repo_info["public_repos"], "followers": repo_info["followers"]})
    return report

print(repo_report(["anthropics", "openai", "mistralai"]))