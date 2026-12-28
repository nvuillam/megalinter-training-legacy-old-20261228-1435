"""Export of the closed pull requests of the code host."""

import json
import os
import sys
import tempfile
import urllib.request

# Reason of the devskim exception (DS137138): the internal code host is only
# reachable inside the company network, where it serves plain HTTP
API = "http://code-host.internal/api"  # DevSkim: ignore DS137138
OUTPUT = os.path.join(tempfile.gettempdir(), "pulls.json")


def fetch(repo, token):
    """Return the closed pull requests of a repository, as parsed JSON."""
    url = API + "/repos/" + repo + "/pulls?state=closed"
    req = urllib.request.Request(url, headers={"Authorization": "token " + token})
    # Reason of the bandit exception: the URL always starts with the constant
    # API address, so it can never be a file: or custom scheme
    with urllib.request.urlopen(req) as response:  # nosec B310
        return json.loads(response.read())


def save(pulls, path):
    """Write the pull requests as JSON (not pickle: it is unsafe to load)."""
    with open(path, "w", encoding="utf-8") as f:
        json.dump(pulls, f)


def restore(path):
    """Read the pull requests written by save."""
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def run(repos):
    """Fetch the pull requests of the repositories and save them."""
    token = os.environ.get("CODE_HOST_TOKEN")
    pulls = []
    for r in repos:
        data = fetch(r, token)
        pulls.append(data)
    save(pulls, OUTPUT)
    return pulls


if __name__ == "__main__":
    run(sys.argv[1:])
