# # Warm-up (10 min) — from memory, write a class called Stack with push(item), pop(), peek() (returns top item without removing), and is_empty(). No looking anything up. This is a classic data structure and it comes up in interviews.

# class Stack:
#     def __init__(self):
#         self.list = []

#     def push(self, item):
#         self.list.append(item)

#     def pop(self):
#         self.list.pop()

#     def peek(self):
#         return self.list[0]

#     def is_empty(self):
#         return len(self.list) == 0


# CHALLENGE — GitHub Team Analyzer
#
# Build a system that analyzes a GitHub organization's
# engineering team activity.
#
# Requirements:
#
# A RepoStats class that:
# - Takes a repo dict from the GitHub API response
# - Has properties: name, stars, language, forks, open_issues
# - Has a method health_score() that returns a score 0-100:
#     starts at 50
#     +20 if open_issues < 10
#     +10 if forks > 50
#     +20 if stars > 500
#     -20 if open_issues > 100
# - Has a method to_dict() for JSON serialization
#
# A TeamAnalyzer class that:
# - Takes an org_name on init
# - Has a method fetch() that hits the GitHub API and
#   stores repos as RepoStats objects
#   URL: https://api.github.com/orgs/{org_name}/repos
# - Has a method top_repos(n=3) that returns the top n
#   repos by health_score, as a list of to_dict() results DONE
# - Has a method language_breakdown() that returns a dict DONE
#   of language counts, ignoring None languages

# - Has a method save_report(filename) that saves a report DONE
#   dict to JSON with:
#     "org": org_name
#     "total_repos": count
#     "language_breakdown": the breakdown dict
#     "top_repos": top 3 by health score

# - Has a method load_report(filename) that loads and DONE
#   returns the saved report dict, or returns None if
#   file doesn't exist
#
# Error handling:
# - fetch() should handle API failures gracefully
# - Any repo with missing fields should be skipped, not crash DONE
#
# Test with "anthropics" and "openai"
# After fetching, print the top 3 repos and language breakdown
# Save the report, load it back, verify it matches

#lets start with the analyzer class for just the fetching and then the feeding to RepoStats, then do repostats completely, then go back
# ok repo stats done completely 


import requests, json

class RepoStats:
    def __init__(self, repo):
        #kind of getting these twice which is not necessary but would clean it up in second pass
        self.name = repo.get("name")
        self.stars = repo.get("stargazers_count")
        self.language = repo.get("language")
        self.forks = repo.get("forks")
        self.open_issues = repo.get("open_issues")

    def to_dict(self):
        return self.__dict__

    def health_score(self):
        score = 50
        if self.open_issues < 10: score += 20
        if self.forks > 50: score += 10
        if self.stars > 500: score += 20
        if self.open_issues > 100: score -= 20
        return score
        

class TeamAnalyzer:
    def __init__(self, org_name):
        self.org_name = org_name
        self.repos = []
        self.fetch()

    def fetch(self):
        try:
            response = requests.get(f"https://api.github.com/orgs/{self.org_name}/repos")
            response = requests.get(f"https://api.github.  lakdsjflaksjflskjflkj kcom/orgs/{self.org_name}/repos")
        except Exception as e:
            print(f"api failure {e}")
        repos = response.json()
        for repo in repos:
            #would maybe set this up as a private method on a second pass just the check that those exist
            name = repo.get("name")
            stars = repo.get("stargazers_count")
            forks = repo.get("forks")
            language = repo.get("language")
            open_issues = repo.get("open_issues")
            if None not in [name, stars, forks, language, open_issues]:
                self.repos.append(RepoStats(repo))

    def top_repos(self):
        repos_sorted = sorted(self.repos, key= lambda repo: repo.health_score(), reverse=True)
        return [repo.to_dict() for repo in repos_sorted[0:3]]

    def language_breakdown(self):
        # don't need to check if exists because I already did
        report = {}
        for repo in self.repos:
            report[repo.to_dict()["language"]] = report.get(repo.to_dict()["language"], 0) + 1
        return report

    def save_report(self, filename):
        report = {
            "org": self.org_name,
            "total_repos": len(self.repos),
            "language_breakdown": self.language_breakdown(),
            "top_repos": self.top_repos()
        }
        with open(filename, "w") as f:
            json.dump(report, f)

    def load_report(self, filename):
        try:
            with open(filename, "r") as f:
                return json.load(f)
        except FileNotFoundError:
            return None

team = TeamAnalyzer("anthropics")
print([repo.health_score() for repo in team.repos])
print(team.language_breakdown())
team.save_report("repo_report.json")
print(team.load_report("repo_report.json"))
print(team.load_report("repo_reportzzzz.json"))