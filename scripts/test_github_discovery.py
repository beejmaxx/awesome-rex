import json
import unittest
from subprocess import CompletedProcess
from unittest.mock import patch

import github_discovery as discovery


def node(name, **fields):
    return {"id": name.lower(), "nameWithOwner": name, "url": f"https://github.com/{name}",
            "description": "A tool", "pushedAt": "2020-01-01", "stargazerCount": 1,
            "isArchived": False, "isFork": False, **fields}


class TopicTests(unittest.TestCase):
    def test_combines_topics_and_excludes_listed_archived_and_forked_repos(self):
        tool = node("User/Tool")
        sources = {"rex-plugin": [tool, node("a/old", isArchived=True)],
                   "rex-plugins": [node("b/fork", isFork=True)],
                   "rex": [tool, node("other/known"), node("beejmaxx/awesome-rex")]}
        with patch.object(discovery, "topic_repositories", side_effect=sources.__getitem__):
            found = discovery.topic_candidates("- [Known](https://github.com/Other/Known/blob/main/docs/rex.md)")
        self.assertEqual([r["repository"] for r in found], ["User/Tool"])
        self.assertEqual(found[0]["topics"], ["rex-plugin", "rex"])

    def test_consumes_all_pages_and_rejects_a_partial_scan(self):
        def page(name, more):
            return {"data": {"topic": {"repositories": {"nodes": [node(name)],
                                                       "pageInfo": {"hasNextPage": more}}}}}

        pages = [page("a/one", True), page("a/two", False)]
        with patch.object(discovery.subprocess, "run", return_value=CompletedProcess([], 0, json.dumps(pages))):
            self.assertEqual([r["id"] for r in discovery.topic_repositories("rex")], ["a/one", "a/two"])
        with patch.object(discovery.subprocess, "run", return_value=CompletedProcess([], 0, json.dumps(pages[:1]))):
            with self.assertRaisesRegex(RuntimeError, "last page"):
                list(discovery.topic_repositories("rex"))

    def test_retry_and_repo_changes_reopen_review_but_star_changes_do_not(self):
        def candidate(name, **fields):
            return {"id": name, "repository": name, "description": "", "pushedAt": "2020-01-01",
                    "topics": ["rex"], "stars": 1, **fields}

        old = candidate("a/old")
        reviewed = {old["id"]: {"revision": discovery.revision(old), "reviewedAt": "2026-12-20", "decision": "skip"}}
        self.assertEqual(discovery.pending_reviews([dict(old, stars=500)], reviewed), [])
        for changed in (dict(old, pushedAt="2026-12-21"), dict(old, topics=["rex-plugin", "rex"]),
                        dict(old, description="Adds Rex support")):
            self.assertEqual(discovery.pending_reviews([changed], reviewed), [changed])
        reviewed[old["id"]]["decision"] = "retry"
        plugin = candidate("c/plugin", topics=["rex-plugins"])
        new = candidate("b/new", stars=50)
        self.assertEqual(discovery.pending_reviews([old, new, plugin], reviewed), [plugin, new, old])


if __name__ == "__main__":
    unittest.main()
