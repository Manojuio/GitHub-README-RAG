import requests

class GitHubFetcher:
    @staticmethod
    def fetch_readme(repo_url: str) -> str:
        repo_url = repo_url.rstrip('/')
        parts = repo_url.split('/')
        if len(parts) < 5:
           raise ValueError("Invalid GitHub repository URL.")
        owner, repo = parts[-2], parts[-1]
        branches = ['main', 'master']
        filenames = ['README.md', 'README.MD', 'readme.md', 'Readme.md']

        for branch in branches:
            for filename in filenames:
                raw_url = f"https://raw.githubusercontent.com/{owner}/{repo}/{branch}/{filename}"
                response = requests.get(raw_url)
                if response.status_code == 200:
                    return response.text
        raise FileNotFoundError("README file not found in the repository.")