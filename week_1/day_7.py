# # -------------------------------------------------------
# # Broken script 1
# # What's wrong? What line? What will actually happen when you run it?

# # def calculate_average(numbers):
# #     total = 0
# #     for n in numbers:
# #         total += n
# #     return total / len(numbers)

# # scores = [88, 92, 79, 95, 84]
# # scores.append("N/A")
# # print(f"Average: {calculate_average(scores)}")
# # when you append "N/A" and try to do math with it, a TypeError will be raised


# # -------------------------------------------------------
# # Broken script 2 — two bugs
# # Diagnose both before running.

# # def process_users(users):
# #     active = []
# #     for user in users:
# #         if user["status"] == "active":
# #             active.append(user)
    
# #     return sorted(active, key=lambda u: u["name"], reverse=True)

# # users = [
# #     {"name": "Alice", "status": "active"},
# #     {"name": "Bob", "status": "inactive"},
# #     {"name": "carol", "status": "active"},
# #     {"name": "Diana", "status": "active"},
# # ]

# # result = process_users(users)
# # for user in result:
# #     print(f"{user["name"]}: {user["points"]}")

# # something with the lowercase carol here, it won't be sorted properly
# # no points key



# # -------------------------------------------------------
# # Broken script 3 — logic bug, no crash
# # This runs without error but produces wrong output.
# # What is it supposed to do, what does it actually do, and why?

# def find_max(numbers):
#     max_val = 0
#     for n in numbers:
#         if n > max_val:
#             max_val = n
#     return max_val

# print(find_max([3, 7, 2, 9, 4]))   # correct: 9
# print(find_max([-3, -7, -2, -9]))  # should be -2, what does it return?

# # returns 0 since we started there, should really start with the first item in the list



# # -------------------------------------------------------
# # Broken script 4 — real-world flavor
# # This is the kind of bug that shows up in support tickets.
# # A customer says "my script randomly fails sometimes but not always."
# # Why? What's the fix?

# import json

# def load_config(filename):
#     with open(filename, "r") as f:
#         config = json.load(f)
#     return config

# def connect(filename):
#     config = load_config(filename)
#     host = config["host"]
#     port = config["port"]
#     timeout = config["timeout"]
#     print(f"connecting to {host}:{port} with timeout {timeout}s")

# connect("config.json")

# # you are assuming host, port and timeout will always be there

# # -------------------------------------------------------
# # Broken script 5 — hardest
# # Three bugs. Find all three before running.

# def build_report(log_file):
#     with open(log_file) as f: # need "r" here in the open call
#         lines = f.readlines()
    
#     report = {
#         "total": len(lines),
#         "errors": [],
#         "summary": {}
#     }
    
#     for line in lines:
#         parts = line.split(" ", 3)
#         level = parts[2]
#         message = parts[3]
        
#         if level == "ERROR":
#             report["errors"].append(message)
        
#         report["summary"][level] = report["summary"].get(level, 0) + 1
    
#     error_rate = report["errors"] / report["total"] * 100 # report["errors"] doesn't give you the count, need len()
#     print(f"Error rate: {error_rate:.1f}%")
    
#     return report

# build_report("logs_file.json")
















import requests
import json
from requests.exceptions import HTTPError, Timeout

# -------------------------------------------------------
# CHALLENGE — GitHub Org Scanner
#
# Write a function org_scan(org_name) that does the following:
#
# 1. Hits https://api.github.com/orgs/{org_name}/repos
#    to get all public repos for an org
#
# 2. Builds a report dict:
#    {
#      "org": "anthropics",
#      "total_repos": 12,
#      "total_stars": 9823,
#      "top_3": [            # top 3 repos by stars
#        {"name": "...", "stars": 123, "language": "Python"},
#        ...
#      ],
#      "languages": {        # count of repos per language
#        "Python": 5,
#        "TypeScript": 3,
#        ...
#      }
#    }
#
# 3. Saves the report to "{org_name}_report.json"
#
# 4. Returns the report dict
#
# Requirements:
# - Handle missing language (some repos return null — don't crash)
# - Use safe error handling on the API call
# - Print a one-line summary when done:
#   "anthropics: 12 repos, 9823 total stars"
#
# Test with: "anthropics" and "openai"


def org_scan(org_name):
    try:
        response = requests.get(f"https://api.github.com/orgs/{org_name}/repos")
        response_dict = response.json()
        report_dict = {
            "org": org_name,
            "total_repos": len(response_dict),
            "total_stars": 0,
            "top_3": [],
            "languages": {}
        }
        repos_sorted_by_stars = sorted(response_dict, key= lambda repo: repo["stargazers_count"], reverse=True)
        report_dict["top_3"] = [{"name": repo["name"], "stars": repo["stargazers_count"], "language": repo.get("language", None)} for repo in repos_sorted_by_stars[0:2]]
        for repo in response_dict:
            report_dict["total_stars"] += repo["stargazers_count"]
            language = repo["language"]
            if language:
                report_dict["languages"][language] = report_dict["languages"].get(language, 0) + 1
        with open(f"{org_name}_report.json", "w") as f:
            json.dump(report_dict, f)

        print(f"{org_name}: {report_dict["total_repos"]} repos, {report_dict["total_stars"]} total stars")

        return report_dict

    except HTTPError as http_error:
        print(http_error)

print(org_scan("anthropics"))
# print(org_scan("openai"))



#  one repo 

# {'id': 439501566, 'node_id': 'R_kgDOGjJC_g', 'name': 'PySvelte', 'full_name': 'anthropics/PySvelte', 'private': False, 'owner': {'login': 'anthropics', 'id': 76263028, 'node_id': 'MDEyOk9yZ2FuaXphdGlvbjc2MjYzMDI4', 'avatar_url': 'https://avatars.githubusercontent.com/u/76263028?v=4', 'gravatar_id': '', 'url': 'https://api.github.com/users/anthropics', 'html_url': 'https://github.com/anthropics', 'followers_url': 'https://api.github.com/users/anthropics/followers', 'following_url': 'https://api.github.com/users/anthropics/following{/other_user}', 'gists_url': 'https://api.github.com/users/anthropics/gists{/gist_id}', 'starred_url': 'https://api.github.com/users/anthropics/starred{/owner}{/repo}', 'subscriptions_url': 'https://api.github.com/users/anthropics/subscriptions', 'organizations_url': 'https://api.github.com/users/anthropics/orgs', 'repos_url': 'https://api.github.com/users/anthropics/repos', 'events_url': 'https://api.github.com/users/anthropics/events{/privacy}', 'received_events_url': 'https://api.github.com/users/anthropics/received_events', 'type': 'Organization', 'user_view_type': 'public', 'site_admin': False}, 'html_url': 'https://github.com/anthropics/PySvelte', 'description': 'A library for bridging Python and HTML/Javascript (via Svelte) for creating interactive visualizations', 'fork': False, 'url': 'https://api.github.com/repos/anthropics/PySvelte', 'forks_url': 'https://api.github.com/repos/anthropics/PySvelte/forks', 'keys_url': 'https://api.github.com/repos/anthropics/PySvelte/keys{/key_id}', 'collaborators_url': 'https://api.github.com/repos/anthropics/PySvelte/collaborators{/collaborator}', 'teams_url': 'https://api.github.com/repos/anthropics/PySvelte/teams', 'hooks_url': 'https://api.github.com/repos/anthropics/PySvelte/hooks', 'issue_events_url': 'https://api.github.com/repos/anthropics/PySvelte/issues/events{/number}', 'events_url': 'https://api.github.com/repos/anthropics/PySvelte/events', 'assignees_url': 'https://api.github.com/repos/anthropics/PySvelte/assignees{/user}', 'branches_url': 'https://api.github.com/repos/anthropics/PySvelte/branches{/branch}', 'tags_url': 'https://api.github.com/repos/anthropics/PySvelte/tags', 'blobs_url': 'https://api.github.com/repos/anthropics/PySvelte/git/blobs{/sha}', 'git_tags_url': 'https://api.github.com/repos/anthropics/PySvelte/git/tags{/sha}', 'git_refs_url': 'https://api.github.com/repos/anthropics/PySvelte/git/refs{/sha}', 'trees_url': 'https://api.github.com/repos/anthropics/PySvelte/git/trees{/sha}', 'statuses_url': 'https://api.github.com/repos/anthropics/PySvelte/statuses/{sha}', 'languages_url': 'https://api.github.com/repos/anthropics/PySvelte/languages', 'stargazers_url': 'https://api.github.com/repos/anthropics/PySvelte/stargazers', 'contributors_url': 'https://api.github.com/repos/anthropics/PySvelte/contributors', 'subscribers_url': 'https://api.github.com/repos/anthropics/PySvelte/subscribers', 'subscription_url': 'https://api.github.com/repos/anthropics/PySvelte/subscription', 'commits_url': 'https://api.github.com/repos/anthropics/PySvelte/commits{/sha}', 'git_commits_url': 'https://api.github.com/repos/anthropics/PySvelte/git/commits{/sha}', 'comments_url': 'https://api.github.com/repos/anthropics/PySvelte/comments{/number}', 'issue_comment_url': 'https://api.github.com/repos/anthropics/PySvelte/issues/comments{/number}', 'contents_url': 'https://api.github.com/repos/anthropics/PySvelte/contents/{+path}', 'compare_url': 'https://api.github.com/repos/anthropics/PySvelte/compare/{base}...{head}', 'merges_url': 'https://api.github.com/repos/anthropics/PySvelte/merges', 'archive_url': 'https://api.github.com/repos/anthropics/PySvelte/{archive_format}{/ref}', 'downloads_url': 'https://api.github.com/repos/anthropics/PySvelte/downloads', 'issues_url': 'https://api.github.com/repos/anthropics/PySvelte/issues{/number}', 'pulls_url': 'https://api.github.com/repos/anthropics/PySvelte/pulls{/number}', 'milestones_url': 'https://api.github.com/repos/anthropics/PySvelte/milestones{/number}', 'notifications_url': 'https://api.github.com/repos/anthropics/PySvelte/notifications{?since,all,participating}', 'labels_url': 'https://api.github.com/repos/anthropics/PySvelte/labels{/name}', 'releases_url': 'https://api.github.com/repos/anthropics/PySvelte/releases{/id}', 'deployments_url': 'https://api.github.com/repos/anthropics/PySvelte/deployments', 'created_at': '2021-12-18T01:29:45Z', 'updated_at': '2026-08-16T02:55:43Z', 'pushed_at': '2021-12-22T04:18:09Z', 'git_url': 'git://github.com/anthropics/PySvelte.git', 'ssh_url': 'git@github.com:anthropics/PySvelte.git', 'clone_url': 'https://github.com/anthropics/PySvelte.git', 'svn_url': 'https://github.com/anthropics/PySvelte', 'homepage': None, 'size': 145, 'stargazers_count': 227, 'watchers_count': 227, 'language': 'Python', 'has_issues': False, 'has_projects': True, 'has_downloads': False, 'has_wiki': False, 'has_pages': False, 'has_discussions': False, 'forks_count': 51, 'mirror_url': None, 'archived': True, 'disabled': False, 'open_issues_count': 0, 'license': {'key': 'apache-2.0', 'name': 'Apache License 2.0', 'spdx_id': 'Apache-2.0', 'url': 'https://api.github.com/licenses/apache-2.0', 'node_id': 'MDc6TGljZW5zZTI='}, 'allow_forking': True, 'is_template': False, 'web_commit_signoff_required': False, 'has_pull_requests': True, 'pull_request_creation_policy': 'all', 'topics': [], 'visibility': 'public', 'forks': 51, 'open_issues': 0, 'watchers': 227, 'default_branch': 'master', 'permissions': {'admin': False, 'maintain': False, 'push': False, 'triage': False, 'pull': True}, 'custom_properties': {'agent_approval_check_repo_local': 'false', 'allow_coworker_prs': 'false', 'is_vendor_fork': 'false', 'repo_protection_L2': 'enable', 'repo_protection_L3': 'enable', 'repo_protection_L3_KIKD': 'disable', 'repo_protection_L3_no_signing': 'disable', 'sast-exempted': 'true'}}