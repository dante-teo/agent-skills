from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

PROBE = Path(__file__).resolve().parents[1] / "skills/boy-scout/scripts/probe.py"


class BehaviorProbe(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)

    def run_probe(self, *args, mode="--record", code=0):
        r = subprocess.run([sys.executable, "-B", PROBE, *args, mode, "before.json"],
                           cwd=self.root, text=True, capture_output=True, timeout=15)
        self.assertEqual(r.returncode, code, r.stderr)
        return r.stderr

    def test_nested_validation(self):
        path = self.root / "text.py"
        path.write_text("def clean(rows):\n    return [r['name'].strip() for r in rows]\n"
                        "def size(rows):\n    return len(clean(rows))\n")
        args = ("text.py", "clean", "size", "--args", '[[{"name":"Ada"}]]')
        self.run_probe(*args)
        self.run_probe(*args, mode="--check")
        path.write_text(path.read_text().replace("len(clean(rows))", "len(rows)"))
        diff = self.run_probe(*args, mode="--check", code=1)
        self.assertIn("size", diff)
        self.assertIn("raise", diff)
        self.assertIn("return", diff)
        self.assertNotIn("clean", diff)

    def test_argument_and_type_changes(self):
        path = self.root / "lookup.py"
        code = "def get(x, *, strict):\n    if strict: raise ValueError('a', x)\n    return (x,)\n"
        path.write_text(code)
        args = ("lookup.py", "get", "--args", "[2]", "--kwargs", '{"strict":false}')
        self.run_probe(*args)
        path.write_text(code.replace("'a'", "'b'"))
        self.assertIn("ValueError", self.run_probe(*args, mode="--check", code=1))
        path.write_text(code.replace("(x,)", "[x]"))
        self.assertIn("tuple", self.run_probe(*args, mode="--check", code=1))
        self.run_probe(*args, "--args", "[1]", mode="--check", code=2)

    def test_refuse_invalid_seed_and_overwrite(self):
        (self.root / "data.py").write_text("def get(x): return x.upper()\n")
        self.run_probe("data.py", "get", "--args", "[null]", code=2)
        base = self.root / "before.json"
        self.assertFalse(base.exists())
        base.write_text("existing")
        self.run_probe("data.py", "get", "--args", '["ok"]', code=1)
        self.assertEqual(base.read_text(), "existing")

    def test_node(self):
        path = self.root / "parse.mjs"
        src = """export async function parse(x) {
          if (typeof x !== 'string') throw Object.assign(new Error('bad'), { code: 'E1' })
          return x.trim()
        }"""
        path.write_text(src)
        args = ("parse.mjs", "parse", "--args", '["ok"]')
        self.run_probe(*args)
        self.run_probe(*args, mode="--check")
        path.write_text(src.replace("E1", "E2"))
        self.assertIn("E2", self.run_probe(*args, mode="--check", code=1))

    def test_error_precedence_across_records(self):
        path = self.root / "convert.py"
        path.write_text("def convert(rows):\n"
                        "    names = [r['name'].strip() for r in rows]\n"
                        "    return list(zip(names, [int(r['size']) for r in rows]))\n")
        args = ("convert.py", "convert", "--args", '[[{"name":"A","size":"2"}]]')
        self.run_probe(*args)
        path.write_text("def convert(rows):\n"
                        "    return [(r['name'].strip(), int(r['size'])) for r in rows]\n")
        diff = self.run_probe(*args, mode="--check", code=1)
        self.assertIn("AttributeError", diff)
        self.assertIn("TypeError", diff)

    def test_flag_dependent_order_in_node(self):
        path = self.root / "normalize.mjs"
        path.write_text("""export function normalize(rows, strict) {
          const clean = rows.map(r => r.path.trim())
          return clean.map((path, i) => strict ? [path, rows[i].tag.toUpperCase()] : path)
        }""")
        args = ("normalize.mjs", "normalize",
                "--args", '[[{"path":"a","tag":"x"}],false]',
                "--args", '[[{"path":"a","tag":"x"}],true]')
        self.run_probe(*args)
        path.write_text("""export function normalize(rows, strict) {
          return rows.map(r => strict ? [r.path.trim(), r.tag.toUpperCase()] : r.path.trim())
        }""")
        diff = self.run_probe(*args, mode="--check", code=1)
        self.assertIn("trim", diff)
        self.assertIn("toUpperCase", diff)
