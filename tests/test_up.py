"""Keep the editable UP records and the local BMUml viewer in agreement."""

import re
import unittest

from docs.up.render import ROOT, read_model


class ProjectModelTests(unittest.TestCase):
    def test_scenarios_reachable_from_index_and_views(self):
        model = read_model()
        index = (ROOT / "README.md").read_text()
        goals = model["goals"]
        actors = set(re.findall(r"^\| (A-\d+) \|", index, re.MULTILINE))
        self.assertTrue(goals)
        self.assertTrue(actors)
        for key, record in goals.items():
            self.assertIn(f"]({key}.md)", index)
            self.assertEqual(len(record["flows"]), 2, key)
        shown = set()
        roles = set()
        for diagram in model["diagrams"]:
            view = diagram["view"]
            self.assertTrue(view["title"])
            for message in view.get("messages", []):
                if "modelId" in message:
                    self.assertIn(message["modelId"], goals)
            if view["type"] == "use-case":
                shown.update(item["modelId"] for item in view["useCases"])
                roles.update(item["modelId"] for item in view["actors"])
        self.assertEqual(shown, set(goals))
        self.assertEqual(roles, actors)

    def test_links_and_supporting_checks_resolve(self):
        for page in ROOT.rglob("*.md"):
            text = page.read_text()
            for link in re.findall(r'\]\(([^)]+)\)', text):
                if '://' in link:
                    continue
                path, _, section = link.partition('#')
                target = page.parent / path if path else page
                self.assertTrue(target.exists(), f"{page.name} -> {link}")
                if section:
                    headings = re.findall(r'^#+ (.+)$', target.read_text(), re.MULTILINE)
                    self.assertIn(section, [h.lower().replace(" ", "-") for h in headings])
            for method, path in re.findall(r'\[`(test_\w+)`\]\(([^)]+)\)', text):
                self.assertIn(f"def {method}(", (page.parent / path).read_text())

    def test_diagram_endpoints_and_guard_order(self):
        for diagram in read_model()["diagrams"]:
            view = diagram["view"]
            with self.subTest(view=view["title"]):
                nodes = [item["id"] for group in ("actors", "useCases", "lifelines", "classes",
                                                  "components", "nodes", "artifacts")
                         for item in view.get(group, [])]
                self.assertTrue(nodes)
                ids = nodes.copy()
                if "subject" in view:
                    ids.append(view["subject"]["id"])
                for edge in view.get("relationships", []):
                    ids.append(edge["id"])
                    self.assertIn(edge["source"], nodes)
                    self.assertIn(edge["target"], nodes)
                messages = []
                for message in view.get("messages", []):
                    self.assertIn(message["from"], nodes)
                    self.assertIn(message["to"], nodes)
                    messages.append(message["id"])
                ids.extend(messages)
                self.assertEqual(len(ids), len(set(ids)))
                previous = -1
                for fragment in view.get("fragments", []):
                    positions = []
                    for operand in fragment["operands"]:
                        self.assertTrue(operand["guard"].strip())
                        self.assertTrue(operand["messageIds"])
                        positions.extend(messages.index(key) for key in operand["messageIds"])
                    self.assertGreater(positions[0], previous)
                    self.assertEqual(positions, list(range(positions[0], positions[-1] + 1)))
                    previous = positions[-1]
