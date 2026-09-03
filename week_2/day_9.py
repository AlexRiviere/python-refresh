import requests, time

def fetch_repo(repo):
    try:
        response = requests.get(f"https://api.github.com/repos/{repo}")
        response.raise_for_status()
        return response
    except Exception as e:
        print(f"An exception occured during the get request {e}")
        return

def get_repo_info(repos):
    results = []
    for repo in repos:
        response = fetch_repo(repo)
        if response == None: continue
        data = response.json()
        # message for rate limit {'message': "API rate limit exceeded for 134.82.68.167. (But here's the good news: Authenticated requests get a higher rate limit. Check out the documentation for more details.)", 'documentation_url': 'https://docs.github.com/rest/overview/resources-in-the-rest-api#rate-limiting'}
        backoff = 2
        while "API rate limit exceeded" in data.get("message", "") and backoff < 100:
            # exponential backoff
            time.sleep(backoff)
            response = fetch_repo(repo)
            if response == None:
                backoff = 100
                break
            data = response.json()
            backoff *= 2
        if backoff >= 100: continue
        results.append({
            "name": data.get("name", "unknown"),
            "stars": data.get("stargazers_count", 0),
            "language": data.get("language", "unspecified"),
            "last_commit": data.get("pushed_at", "no commits yet")
        })
    return results

# repos = ["anthropics/anthropic-sdk-python", "openai/openai-python", "invalid/doesnotexist999"]
repos = ["anthropics/anthropic-sdk-python", "openai/openai-python", "invalid/doesnotexist999"]
results = get_repo_info(repos)
for r in results:
    print(f"{r['name']}: {r['stars']} stars, {r['language']}, last commit {r['last_commit']}")





# if we get a message saying that we have reached the rate limit, I want to wait and then try again 
# that's backoff
# backoff needs to be updated
# but there needs to be a limit so only keep doing this if backoff is < 100 
# also need to be careful though that there are no other errors, what happens if there is another error that comes up? backoff will go to 100 and we need to skip this repo 