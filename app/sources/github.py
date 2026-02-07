import requests

GITHUB_API = "https://api.github.com/users/{}"

def check_github_user(username: str):
    url = GITHUB_API.format(username)
    r = requests.get(url, timeout=5)

    if r.status_code == 404:
        return {
            "source": "GitHub",
            "found": False
        }

    if r.status_code != 200:
        return {
            "source": "GitHub",
            "error": "GitHub API error"
        }

    data = r.json()

    return {
        "source": "GitHub",
        "found": True,
        "username": data.get("login"),
        "public_repos": data.get("public_repos"),
        "followers": data.get("followers"),
        "created_at": data.get("created_at"),
        "profile_url": data.get("html_url")
    }
