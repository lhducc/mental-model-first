"""Regression tests for deterministic packaging and fail-closed inventory."""
import hashlib
import json
import shutil
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile
from scripts.build_skill import build, ROOT, EXPECTED

class PackagingTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.work = Path(self.tmp.name)
        self.source = self.work / "source"
        shutil.copytree(ROOT / "skills", self.source / "skills")
        for name in ("compatibility", "installation"):
            shutil.copytree(ROOT / name, self.source / name)
        for name in ("manifest.json", "recommendations.json", "DISCOVERY.md", "INSTALL.md"):
            shutil.copy2(ROOT / name, self.source / name)

    def test_archives_and_reproducibility(self):
        a, b = self.work / "a", self.work / "b"
        build(self.source, a)
        build(self.source, b)
        self.assertEqual({p.name:p.read_bytes() for p in a.iterdir()}, {p.name:p.read_bytes() for p in b.iterdir()})
        with ZipFile(a / "mental-model-first.zip") as z:
            self.assertEqual(set(z.namelist()), {x.removeprefix("skills/") for x in EXPECTED})
            for name in EXPECTED:
                self.assertEqual(z.read(name.removeprefix("skills/")), (self.source / name).read_bytes())
        with ZipFile(a / "setup-bundle.zip") as z:
            m = json.loads(z.read("manifest.json"))
            for name in m["skill_files"]:
                self.assertEqual(z.read(name), (self.source / name).read_bytes())
            self.assertEqual(z.read("project-instructions.md"), (a / "project-instructions.md").read_bytes())
        with ZipFile(a / "references.zip") as z:
            self.assertEqual(set(z.namelist()), {x.removeprefix("skills/mental-model-first/") for x in EXPECTED if "/references/" in x})
        for line in (a / "SHA256SUMS.txt").read_text().splitlines():
            digest, name = line.split("  ", 1)
            self.assertEqual(digest, hashlib.sha256((a / name).read_bytes()).hexdigest())

    def test_missing_reference_rejected(self):
        (self.source / "skills/mental-model-first/references/dynamic-interactive.md").unlink()
        with self.assertRaisesRegex(ValueError, "inventory"):
            build(self.source, self.work / "out")

    def test_extra_file_rejected(self):
        (self.source / "skills/mental-model-first/extra.md").write_text("extra")
        with self.assertRaisesRegex(ValueError, "inventory"):
            build(self.source, self.work / "out")

    def test_version_mismatch_rejected(self):
        p = self.source / "manifest.json"
        m = json.loads(p.read_text())
        m["skill_version"] = "invalid"
        p.write_text(json.dumps(m))
        with self.assertRaisesRegex(ValueError, "version mismatch"):
            build(self.source, self.work / "out")

    def test_duplicate_manifest_entry_rejected(self):
        p = self.source / "manifest.json"
        m = json.loads(p.read_text())
        m["skill_files"].append(m["skill_files"][0])
        p.write_text(json.dumps(m))
        with self.assertRaisesRegex(ValueError, "inventory"):
            build(self.source, self.work / "out")

if __name__ == "__main__":
    unittest.main()
