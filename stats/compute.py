"""Average waiting time of the pull requests before their first review."""

import datetime
import json
import os
import sys

DEBUG = True


def load(path):
    """Read the pull requests of a JSON file."""
    with open(path, encoding="utf-8") as f:
        return json.loads(f.read())


def hours_between(a, b):
    """Hours elapsed between two datetimes."""
    return (b - a).total_seconds() / 3600


def compute(pulls):
    """Average waiting time in hours, by repository."""
    result = {}
    for p in pulls:
        if p["first_review"] is None:
            continue
        created = datetime.datetime.strptime(p["created"], "%Y-%m-%dT%H:%M:%SZ")
        reviewed = datetime.datetime.strptime(p["first_review"], "%Y-%m-%dT%H:%M:%SZ")
        repo = p["repo"]
        if repo not in result:
            result[repo] = []
        result[repo].append(hours_between(created, reviewed))
    averages = {}
    for repo, waits in result.items():
        averages[repo] = sum(waits) / len(waits)
    return averages


def export(averages, target):
    """Write the averages in the target folder, created if needed."""
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "averages.json"), "w", encoding="utf-8") as out:
        out.write(json.dumps(averages))


def main():
    """Compute the averages of a pulls file and export them."""
    try:
        pulls = load(sys.argv[1])
    except (IndexError, OSError, ValueError):
        print("cannot read pulls")
        return 1
    averages = compute(pulls)
    export(averages, sys.argv[2])
    if DEBUG:
        print(averages)
    return 0


if __name__ == "__main__":
    sys.exit(main())
