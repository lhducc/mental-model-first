"""Build canonical skill artifacts from a reviewed checkout (standard library only)."""
import argparse
import hashlib
import json
import re
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parents[1]
EXPECTED = {
    "skills/mental-model-first/SKILL.md",
    "skills/mental-model-first/references/patterns.md",
    "skills/mental-model-first/references/visual-design.md",
    "skills/mental-model-first/references/dynamic-interactive.md",
}

def archive(path, entries):
    with ZipFile(path, "w", compression=ZIP_DEFLATED) as z:
        for name, content in sorted(entries.items()):
            info = ZipInfo(name, (1980, 1, 1, 0, 0, 0))
            info.compress_type = ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            z.writestr(info, content)
    with ZipFile(path) as z:
        if set(z.namelist()) != set(entries) or z.testzip() is not None:
            raise ValueError("Archive integrity failed")
        for name, content in entries.items():
            if z.read(name) != content:
                raise ValueError("Archive content mismatch: " + name)

def build(root, out):
    manifest_path = root / "manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    names = manifest["skill_files"]
    if len(names) != len(EXPECTED) or set(names) != EXPECTED:
        raise ValueError("Manifest inventory mismatch")
    if manifest["skill_root"] != "skills/mental-model-first" or manifest["entry_point"] != "skills/mental-model-first/SKILL.md":
        raise ValueError("Unexpected skill root or entry point")
    actual = {p.relative_to(root).as_posix() for p in (root / manifest["skill_root"]).rglob("*") if p.is_file() or p.is_symlink()}
    if actual != EXPECTED:
        raise ValueError("Canonical inventory mismatch")
    for name in names:
        p = root / name
        if p.is_symlink() or not p.resolve().is_relative_to(root.resolve()):
            raise ValueError("Unsafe source path")
    files = {name: (root / name).read_bytes() for name in names}
    entry = files[manifest["entry_point"]]
    match = re.match(rb"---\r?\n(.*?)\r?\n---\r?\n", entry, re.S)
    if not match:
        raise ValueError("Missing YAML front matter")
    ver = re.search(rb'^  version: "([^"]+)"\r?$', match.group(1), re.M)
    if not ver or ver.group(1).decode() != manifest["skill_version"]:
        raise ValueError("Skill version mismatch")
    rec = json.loads((root / "recommendations.json").read_text(encoding="utf-8"))
    if rec["skill_version"] != manifest["skill_version"]:
        raise ValueError("Recommendation version mismatch")
    body = entry[match.end():]
    if not body.lstrip().startswith(b"# Mental Model First"):
        raise ValueError("Missing instruction body")
    # Count the exact generated body, including whitespace.
    if manifest.get("project_instruction_max_chars") != 7000 or len(body.decode("utf-8")) > 7000:
        raise ValueError("Project instruction character budget exceeded or invalid")
    if len(body.decode("utf-8").encode("utf-16-le")) // 2 > 7000:
        raise ValueError("Project instruction character budget exceeded (UTF-16)")
    out.mkdir(parents=True, exist_ok=True)
    native = {name.removeprefix("skills/"): content for name, content in files.items()}
    refs = {name.removeprefix("skills/mental-model-first/"): content for name, content in files.items() if "/references/" in name}
    archive(out / "mental-model-first.zip", native)
    archive(out / "references.zip", refs)
    (out / "project-instructions.md").write_bytes(body)
    (out / "manifest.json").write_bytes(manifest_path.read_bytes())
    archive(out / "setup-bundle.zip", {**files, "manifest.json": manifest_path.read_bytes(), "project-instructions.md": body, "recommendations.json": (root / "recommendations.json").read_bytes(), **{name: (root / name).read_bytes() for name in ("DISCOVERY.md", "INSTALL.md", "compatibility/PROTOCOL.md", "compatibility/chatgpt.json", "compatibility/claude.json", "compatibility/gemini.json", "installation/chatgpt.md", "installation/claude.md", "installation/gemini.md", "installation/packaging.md", "installation/web-quickstart.md")}})
    outputs = ["mental-model-first.zip", "references.zip", "project-instructions.md", "manifest.json", "setup-bundle.zip"]
    (out / "SHA256SUMS.txt").write_text("".join(f"{hashlib.sha256((out / name).read_bytes()).hexdigest()}  {name}\n" for name in sorted(outputs)), encoding="utf-8")
    print("Verified skill inventory, versions and archive contents:", manifest["skill_version"], manifest["distribution_revision"])

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=ROOT / "dist")
    args = parser.parse_args()
    build(ROOT, args.output)
