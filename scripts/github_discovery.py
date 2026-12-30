"""Find unlisted public repositories tagged for Rex. Run this file to print candidates as JSON."""
import json
import re
import subprocess
from pathlib import Path

TOPICS = ("rex-plugin", "rex-plugins", "rex")
SKIP_REPOS = {"beejmaxx/awesome-rex"}
SKIP_OWNERS = {"user-attachments", "orgs", "settings", "features", "sponsors"}
REPO = re.compile(r"https://github\.com/([\w.-]+/[\w.-]+)")
QUERY = """
query($topic: String!, $endCursor: String) {
  topic(name: $topic) {
    repositories(first: 100, after: $endCursor, privacy: PUBLIC, orderBy: {field: NAME, direction: ASC}) {
      nodes { id nameWithOwner url description pushedAt stargazerCount isFork isArchived }
      pageInfo { hasNextPage endCursor }
    }
  }
}
"""


def repositories(text):
    for repo in REPO.findall(text):
        repo = repo.rstrip(".").removesuffix(".git")
        if repo.split("/")[0].lower() not in SKIP_OWNERS:
            yield repo


def topic_repositories(topic):
    result = subprocess.run(
        ["gh", "api", "graphql", "--paginate", "--slurp", "-f", f"query={QUERY}", "-f", f"topic={topic}"],
        capture_output=True, text=True, timeout=240, check=True,
    )
    pages = json.loads(result.stdout)
    for page in pages:
        if page.get("errors"):
            raise RuntimeError(f"GitHub returned an incomplete result for {topic}")
        yield from page["data"]["topic"]["repositories"]["nodes"]
    if not pages or pages[-1]["data"]["topic"]["repositories"]["pageInfo"]["hasNextPage"]:
        raise RuntimeError(f"GitHub did not return the last page for {topic}")


def topic_candidates(readme):
    listed = {repo.lower() for repo in repositories(readme)} | SKIP_REPOS
    found = {}
    for topic in TOPICS:
        for node in topic_repositories(topic):
            name = node["nameWithOwner"]
            if node["isFork"] or node["isArchived"] or name.lower() in listed:
                continue
            key = node["id"]
            if key not in found:
                found[key] = {
                    "id": key, "repository": name, "url": node["url"],
                    "description": node["description"] or "", "pushedAt": node["pushedAt"],
                    "stars": node["stargazerCount"], "topics": [],
                }
            if topic not in found[key]["topics"]:
                found[key]["topics"].append(topic)
    return list(found.values())


def revision(candidate):
    return [candidate["repository"].lower(), candidate["pushedAt"], sorted(candidate["topics"]), candidate["description"]]


def pending_reviews(candidates, reviewed):
    """Put unseen projects first. Revisit decisions after a push or a change in topic or description."""
    pending = []
    for candidate in candidates:
        previous = reviewed.get(candidate["id"], {})
        if previous.get("decision") != "retry" and previous.get("revision") == revision(candidate):
            continue
        pending.append(candidate)
    return sorted(pending, key=lambda c: (
        reviewed.get(c["id"], {}).get("reviewedAt", ""),
        c["topics"] == ["rex"],
        -c["stars"], c["repository"].lower(),
    ))


if __name__ == "__main__":
    readme = Path(__file__).resolve().parents[1] / "README.md"
    print(json.dumps(pending_reviews(topic_candidates(readme.read_text(encoding="utf-8")), {}),
                     ensure_ascii=False, indent=2))
