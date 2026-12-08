"""Regression tests for deterministic packaging and fail-closed inventory."""
import hashlib
import json
import re
import shutil
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile
from scripts.build_skill import build, ROOT, EXPECTED, PLUGIN_SKILL_FILES, PLUGIN_LOGO

class PackagingTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.work = Path(self.tmp.name)
        self.source = self.work / "source"
        shutil.copytree(ROOT / "skills", self.source / "skills")
        for name in ("compatibility", "installation", "assets/brand/vector"):
            shutil.copytree(ROOT / name, self.source / name)
        for name in ("manifest.json", "recommendations.json", "DISCOVERY.md", "INSTALL.md", "plugin.json", "assets/brand/plugin-icon.svg", PLUGIN_LOGO):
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
        with ZipFile(a / "mental-model-first-plugin.zip") as z:
            self.assertEqual(set(z.namelist()), EXPECTED | PLUGIN_SKILL_FILES | {"plugin.json", "assets/brand/plugin-icon.svg", PLUGIN_LOGO})
            for name in EXPECTED:
                self.assertEqual(z.read(name), (self.source / name).read_bytes())
            self.assertEqual(z.read("assets/brand/plugin-icon.svg"), (self.source / "assets/brand/plugin-icon.svg").read_bytes())
            self.assertEqual(z.read(PLUGIN_LOGO), (self.source / PLUGIN_LOGO).read_bytes())
            for name in PLUGIN_SKILL_FILES:
                self.assertEqual(z.read(name), (self.source / name).read_bytes())
            self.assertEqual(z.read("plugin.json"), (self.source / "plugin.json").read_bytes())
            m = json.loads(z.read("plugin.json"))
            self.assertEqual(m["version"], json.loads((self.source / "manifest.json").read_text())["distribution_revision"])
            i = m["extensions"]["com.openai"]["interface"]
            self.assertEqual(i["displayName"], "Mental Model First")
            self.assertEqual(i["logo"], "./assets/brand/plugin-icon.png")
            self.assertEqual(i["composerIcon"], "./assets/brand/plugin-icon.svg")
            agent = z.read("skills/mental-model-first/agents/openai.yaml").decode()
            self.assertIn('display_name: "Mental Model First"', agent)
            skill_description = re.search(r'^  short_description: "([^"]+)"
            self.assertIn('icon_large: "./assets/icon.png"', agent)
        with ZipFile(a / "setup-bundle.zip") as z:
            m = json.loads(z.read("manifest.json"))
            for name in m["skill_files"]:
                self.assertEqual(z.read(name), (self.source / name).read_bytes())
            for name in PLUGIN_SKILL_FILES:
                self.assertEqual(z.read(name), (self.source / name).read_bytes())
            self.assertEqual(z.read(PLUGIN_LOGO), (self.source / PLUGIN_LOGO).read_bytes())
            self.assertEqual(z.read("project-instructions.md"), (a / "project-instructions.md").read_bytes())
            self.assertEqual(z.read("installation/web-quickstart.md"), (self.source / "installation/web-quickstart.md").read_bytes())
        with ZipFile(a / "references.zip") as z:
            self.assertEqual(set(z.namelist()), {x.removeprefix("skills/mental-model-first/") for x in EXPECTED if "/references/" in x})
        for line in (a / "SHA256SUMS.txt").read_text().splitlines():
            digest, name = line.split("  ", 1)
            self.assertEqual(digest, hashlib.sha256((a / name).read_bytes()).hexdigest())

    def test_skill_short_description_out_of_range_rejected(self):
        p = self.source / "skills/mental-model-first/agents/openai.yaml"
        p.write_text(p.read_text().replace(
            'short_description: "Understand complex ideas through clear mental models."',
            'short_description: "Too short."'
        ))
        with self.assertRaisesRegex(ValueError, "short_description|presentation metadata"):
            build(self.source, self.work / "out")

    def test_wrong_plugin_icon_path_rejected(self):
        p = self.source / "plugin.json"
        m = json.loads(p.read_text())
        m["extensions"]["com.openai"]["interface"]["logo"] = "./missing.svg"
        p.write_text(json.dumps(m))
        with self.assertRaisesRegex(ValueError, "presentation"):
            build(self.source, self.work / "out")

    def test_plugin_version_mismatch_rejected(self):
        p = self.source / "plugin.json"
        m = json.loads(p.read_text())
        m["version"] = "0.0.1"
        p.write_text(json.dumps(m))
        with self.assertRaisesRegex(ValueError, "identity or version"):
            build(self.source, self.work / "out")

    def test_icon_geometry_change_rejected(self):
        p = self.source / "assets/brand/plugin-icon.svg"
        p.write_text(p.read_text().replace("#00E5D6", "#00FF00"))
        with self.assertRaisesRegex(ValueError, "canonical square mark"):
            build(self.source, self.work / "out")

    def test_exact_legacy_instruction_body(self):
        out = self.work / "out"
        build(self.source, out)
        entry = (self.source / "skills/mental-model-first/SKILL.md").read_bytes()
        import re
        body = re.match(rb"---\r?\n(.*?)\r?\n---\r?\n", entry, re.S)
        self.assertEqual((out / "project-instructions.md").read_bytes(), entry[body.end():])

    def test_long_core_native_build_not_blocked(self):
        p = self.source / "skills/mental-model-first/SKILL.md"
        p.write_bytes(p.read_bytes() + b"\n" + b"x" * 7001)
        out = self.work / "out"
        build(self.source, out)
        with ZipFile(out / "mental-model-first.zip") as z:
            self.assertEqual(z.read("mental-model-first/SKILL.md"), p.read_bytes())
        with ZipFile(out / "mental-model-first-plugin.zip") as z:
            self.assertEqual(z.read("skills/mental-model-first/SKILL.md"), p.read_bytes())

    def test_description_compatibility_limit(self):
        p = self.source / "skills/mental-model-first/SKILL.md"
        import re
        p.write_bytes(re.sub(rb"^description: .+$", b"description: " + b"x" * 201, p.read_bytes(), flags=re.M))
        with self.assertRaisesRegex(ValueError, "description"):
            build(self.source, self.work / "out")

    def test_missing_examples_rejected(self):
        (self.source / "skills/mental-model-first/references/examples.md").unlink()
        with self.assertRaisesRegex(ValueError, "inventory"):
            build(self.source, self.work / "out")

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
, agent, re.M).group(1)
            self.assertGreaterEqual(len(skill_description), 25)
            self.assertLessEqual(len(skill_description), 64)
            self.assertIn('icon_small: "./assets/icon.png"', agent)
            self.assertIn('icon_large: "./assets/icon.png"', agent)
        with ZipFile(a / "setup-bundle.zip") as z:
            m = json.loads(z.read("manifest.json"))
            for name in m["skill_files"]:
                self.assertEqual(z.read(name), (self.source / name).read_bytes())
            for name in PLUGIN_SKILL_FILES:
                self.assertEqual(z.read(name), (self.source / name).read_bytes())
            self.assertEqual(z.read(PLUGIN_LOGO), (self.source / PLUGIN_LOGO).read_bytes())
            self.assertEqual(z.read("project-instructions.md"), (a / "project-instructions.md").read_bytes())
            self.assertEqual(z.read("installation/web-quickstart.md"), (self.source / "installation/web-quickstart.md").read_bytes())
        with ZipFile(a / "references.zip") as z:
            self.assertEqual(set(z.namelist()), {x.removeprefix("skills/mental-model-first/") for x in EXPECTED if "/references/" in x})
        for line in (a / "SHA256SUMS.txt").read_text().splitlines():
            digest, name = line.split("  ", 1)
            self.assertEqual(digest, hashlib.sha256((a / name).read_bytes()).hexdigest())

    def test_skill_short_description_out_of_range_rejected(self):
        p = self.source / "skills/mental-model-first/agents/openai.yaml"
        p.write_text(p.read_text().replace(
            'short_description: "Understand complex ideas through clear mental models."',
            'short_description: "Too short."'
        ))
        with self.assertRaisesRegex(ValueError, "short_description|presentation metadata"):
            build(self.source, self.work / "out")

    def test_wrong_plugin_icon_path_rejected(self):
        p = self.source / "plugin.json"
        m = json.loads(p.read_text())
        m["extensions"]["com.openai"]["interface"]["logo"] = "./missing.svg"
        p.write_text(json.dumps(m))
        with self.assertRaisesRegex(ValueError, "presentation"):
            build(self.source, self.work / "out")

    def test_plugin_version_mismatch_rejected(self):
        p = self.source / "plugin.json"
        m = json.loads(p.read_text())
        m["version"] = "0.0.1"
        p.write_text(json.dumps(m))
        with self.assertRaisesRegex(ValueError, "identity or version"):
            build(self.source, self.work / "out")

    def test_icon_geometry_change_rejected(self):
        p = self.source / "assets/brand/plugin-icon.svg"
        p.write_text(p.read_text().replace("#00E5D6", "#00FF00"))
        with self.assertRaisesRegex(ValueError, "canonical square mark"):
            build(self.source, self.work / "out")

    def test_exact_legacy_instruction_body(self):
        out = self.work / "out"
        build(self.source, out)
        entry = (self.source / "skills/mental-model-first/SKILL.md").read_bytes()
        import re
        body = re.match(rb"---\r?\n(.*?)\r?\n---\r?\n", entry, re.S)
        self.assertEqual((out / "project-instructions.md").read_bytes(), entry[body.end():])

    def test_long_core_native_build_not_blocked(self):
        p = self.source / "skills/mental-model-first/SKILL.md"
        p.write_bytes(p.read_bytes() + b"\n" + b"x" * 7001)
        out = self.work / "out"
        build(self.source, out)
        with ZipFile(out / "mental-model-first.zip") as z:
            self.assertEqual(z.read("mental-model-first/SKILL.md"), p.read_bytes())
        with ZipFile(out / "mental-model-first-plugin.zip") as z:
            self.assertEqual(z.read("skills/mental-model-first/SKILL.md"), p.read_bytes())

    def test_description_compatibility_limit(self):
        p = self.source / "skills/mental-model-first/SKILL.md"
        import re
        p.write_bytes(re.sub(rb"^description: .+$", b"description: " + b"x" * 201, p.read_bytes(), flags=re.M))
        with self.assertRaisesRegex(ValueError, "description"):
            build(self.source, self.work / "out")

    def test_missing_examples_rejected(self):
        (self.source / "skills/mental-model-first/references/examples.md").unlink()
        with self.assertRaisesRegex(ValueError, "inventory"):
            build(self.source, self.work / "out")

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
