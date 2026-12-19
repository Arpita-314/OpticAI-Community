"""Documentation drift checks for the public guides.

Run from the repository root after installing the released client wheel:

    python -m unittest discover -s tests -v

Every ```python block that is immediately followed by a ```text block in
guides/ is executed in a scratch folder holding examples/*.csv, and its
stdout must match the text block exactly. Relative Markdown links must
resolve. The archive digest quoted in the docs must match the committed ZIP.
Stdlib only, no network.
"""
import hashlib
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GUIDES = sorted((ROOT / "guides").glob("*.md"))
DOCS = [ROOT / "README.md", ROOT / "PHASE-1.md", ROOT / "SCOPE.md",
        ROOT / "CONTRIBUTING.md", *GUIDES]
ZIP = ROOT / "downloads" / "OpticAI-Client-0.1.0rc3.zip"
PAIR = re.compile(r"```python\n(.*?)```\n\n```text\n(.*?)```", re.S)
LINK = re.compile(r"\]\(([^)\s]+)\)")

try:
    import opticai_client  # noqa: F401
    CLIENT = True
except ImportError:
    CLIENT = False


def scratch():
    folder = Path(tempfile.mkdtemp())
    for csv in (ROOT / "examples").glob("*.csv"):
        shutil.copy(csv, folder / csv.name)
    return folder


@unittest.skipUnless(CLIENT, "install the released opticai_client wheel first")
class GuideExamples(unittest.TestCase):
    def test_python_blocks_match_documented_output(self):
        pairs = [(g, code, out) for g in GUIDES for code, out in PAIR.findall(g.read_text("utf-8"))]
        self.assertGreaterEqual(len(pairs), 3, "expected at least one runnable example per tutorial")
        for guide, code, expected in pairs:
            with self.subTest(guide=guide.name, first_line=code.splitlines()[0]):
                folder = scratch()
                try:
                    run = subprocess.run([sys.executable, "-I", "-c", code], cwd=folder,
                                         capture_output=True, text=True, timeout=60)
                finally:
                    shutil.rmtree(folder, ignore_errors=True)
                self.assertEqual(run.returncode, 0, run.stderr)
                self.assertEqual(run.stdout, expected)

    def test_documented_exit_codes(self):
        folder = scratch()
        self.addCleanup(shutil.rmtree, folder, True)
        (folder / "bad.csv").write_text("wavelength_nm, transmission\n1,1\n")
        for args, code in [(["simulation.csv", "measurement.csv"], 0),
                           (["simulation.csv", "simulation.csv"], 1),
                           (["simulation.csv", "bad.csv"], 2)]:
            with self.subTest(args=args):
                run = subprocess.run([sys.executable, "-I", "-m", "opticai_client", *args],
                                     cwd=folder, capture_output=True, text=True, timeout=60)
                self.assertEqual(run.returncode, code, run.stderr)


class Links(unittest.TestCase):
    def test_relative_links_resolve(self):
        for doc in DOCS:
            if not doc.exists():
                continue
            for target in LINK.findall(doc.read_text("utf-8")):
                if re.match(r"[a-z]+:", target) or target.startswith("#"):
                    continue
                path = target.split("#", 1)[0]
                with self.subTest(doc=doc.name, target=target):
                    self.assertTrue((doc.parent / path).exists(), f"{doc.name} links to missing {target}")


class Digest(unittest.TestCase):
    def test_quoted_digest_matches_archive(self):
        digest = hashlib.sha256(ZIP.read_bytes()).hexdigest()
        quoted = set()
        for doc in DOCS:
            if doc.exists():
                quoted |= set(re.findall(r"\b[0-9a-f]{64}\b", doc.read_text("utf-8")))
        self.assertTrue(quoted, "no archive digest quoted in the docs")
        self.assertEqual(quoted, {digest})


if __name__ == "__main__":
    unittest.main()
