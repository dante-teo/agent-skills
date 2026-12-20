from pathlib import Path
import re
import unittest

import yaml

SKILLS = Path(__file__).resolve().parents[1] / "skills"
COMMON = {"SKILL.md", "agents/openai.yaml"}
CLIENT_FILES = {
    "boy-scout": COMMON | {"scripts/probe.py", "scripts/probe.mjs"},
    "reshape": COMMON,
    "blender-production": COMMON | {
        "references/production.md",
        "references/art-direction.md",
        "references/cinematography.md",
        "references/environmental-construction.md",
        "references/fibers.md",
        "references/final-review.md",
        "references/lighting-and-materials.md",
        "references/visual.md",
        "scripts/preview",
        "scripts/review.py",
    },
}


class Packages(unittest.TestCase):
    def test_distribution_contents(self):
        expected = {SKILLS / name / path for name, files in CLIENT_FILES.items()
                    for path in files}
        actual = set()
        for path in SKILLS.rglob("*"):
            self.assertFalse(path.is_symlink(), f"Skill packages must be self-contained: {path}")
            if not path.is_dir():
                self.assertTrue(path.is_file(), path)
                actual.add(path)
        self.assertSetEqual(actual, expected)

    def test_client_packages(self):
        for name in CLIENT_FILES:
            with self.subTest(skill=name):
                root = SKILLS / name
                entry = (root / "SKILL.md").read_text()
                preamble, header, body = entry.split("---", 2)
                self.assertFalse(preamble)
                meta = yaml.safe_load(header)
                self.assertEqual(meta["name"], name)
                self.assertTrue(meta["description"].strip())
                self.assertTrue(body.strip())
                ui = yaml.safe_load((root / "agents/openai.yaml").read_text())
                self.assertIn("$" + name, ui["interface"]["default_prompt"])
                explicit = name in ("boy-scout", "reshape")
                self.assertIs(meta.get("disable-model-invocation", False), explicit)
                self.assertIs(ui.get("policy", {}).get("allow_implicit_invocation", True),
                              not explicit)
                for doc in root.rglob("*.md"):
                    for link in re.findall(r'\]\(([^)]+)\)', doc.read_text()):
                        if "://" in link or link.startswith("#"):
                            continue
                        target = (doc.parent / link.split("#")[0]).resolve()
                        self.assertIn(root, target.parents)
                        self.assertTrue(target.is_file(), target)
