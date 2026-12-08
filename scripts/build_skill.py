"""Build canonical skill artifacts from a reviewed checkout (standard library only)."""
import argparse
import hashlib
import json
import re
import struct
import xml.etree.ElementTree as ET
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parents[1]
EXPECTED = {
    "skills/mental-model-first/SKILL.md",
    "skills/mental-model-first/references/patterns.md",
    "skills/mental-model-first/references/visual-design.md",
    "skills/mental-model-first/references/dynamic-interactive.md",
    "skills/mental-model-first/references/examples.md",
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

PLUGIN_MANIFEST = "plugin.json"
PLUGIN_ICON = "assets/brand/plugin-icon.svg"
PLUGIN_LOGO = "assets/brand/plugin-icon.png"
MASTER_VECTOR = "assets/brand/vector/master-vector.svg"
SKILL_AGENT_METADATA = "skills/mental-model-first/agents/openai.yaml"
SKILL_AGENT_ICON = "skills/mental-model-first/assets/icon.png"
PLUGIN_SKILL_FILES = {SKILL_AGENT_METADATA, SKILL_AGENT_ICON}
PLUGIN_OUTPUT = "mental-model-first-plugin.zip"

def png_dimensions(data):
    if len(data) < 24 or data[:8] != b"\x89PNG\r\n\x1a\n" or data[12:16] != b"IHDR":
        raise ValueError("Branding asset is not a valid PNG")
    width, height = struct.unpack(">II", data[16:24])
    if width < 48 or height < 48 or width > 4096 or height > 4096 or width != height:
        raise ValueError("Branding PNG must be square and between 48 and 4096 pixels")
    return width, height

def plugin_entries(root, manifest, files):
    source_paths = (PLUGIN_MANIFEST, PLUGIN_ICON, PLUGIN_LOGO, MASTER_VECTOR, *PLUGIN_SKILL_FILES)
    for name in source_paths:
        p = root / name
        if p.is_symlink() or not p.resolve().is_relative_to(root.resolve()):
            raise ValueError("Unsafe plugin source path")
    raw = (root / PLUGIN_MANIFEST).read_bytes()
    icon = (root / PLUGIN_ICON).read_bytes()
    logo = (root / PLUGIN_LOGO).read_bytes()
    skill_plugin_files = {name: (root / name).read_bytes() for name in PLUGIN_SKILL_FILES}
    plugin = json.loads(raw)
    if (plugin.get("$schema") != "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"
            or plugin.get("name") != manifest["name"]
            or plugin.get("version") != manifest["distribution_revision"]):
        raise ValueError("Plugin identity or version mismatch")
    if set(plugin) != {"$schema", "name", "version", "description", "author", "homepage", "repository", "license", "extensions"}:
        raise ValueError("Unexpected plugin manifest fields")
    extensions = plugin["extensions"]
    if set(extensions) != {"com.openai"} or set(extensions["com.openai"]) != {"interface"}:
        raise ValueError("Unexpected plugin capability")
    interface = extensions["com.openai"]["interface"]
    expected_interface = {"displayName", "shortDescription", "longDescription", "developerName", "brandColor", "brandColorDark", "composerIcon", "logo"}
    if set(interface) != expected_interface:
        raise ValueError("Unexpected plugin interface fields")
    if (interface["displayName"] != "Mental Model First"
            or not 0 < len(interface["shortDescription"]) <= 30
            or interface["composerIcon"] != "./assets/brand/plugin-icon.svg"
            or interface["logo"] != "./assets/brand/plugin-icon.png"
            or interface["brandColor"] != "#0B0F14"
            or interface["brandColorDark"] != "#00E5D6"):
        raise ValueError("Plugin presentation mismatch")
    if len(icon) > 5 * 1024 * 1024 or len(logo) > 5 * 1024 * 1024:
        raise ValueError("Plugin icon too large")
    png_dimensions(logo)
    png_dimensions(skill_plugin_files[SKILL_AGENT_ICON])
    agent_metadata = skill_plugin_files[SKILL_AGENT_METADATA].decode("utf-8")
    description_match = re.search(r'^  short_description: "([^"]+)"
    expected_agent_metadata = '\n'.join((
        "interface:",
        '  display_name: "Mental Model First"',
        f'  short_description: "{skill_short_description}"',
        '  icon_small: "./assets/icon.png"',
        '  icon_large: "./assets/icon.png"',
        '  brand_color: "#00E5D6"',
    )) + "\n"
    if agent_metadata != expected_agent_metadata:
        raise ValueError("ChatGPT skill presentation metadata mismatch")
    # The approved square plugin icon uses the canonical master with a 2.5% leftward optical-centering offset (40 px on the 1600 px canvas).
    master = (root / MASTER_VECTOR).read_text(encoding="utf-8")
    expected = re.sub(r"<svg[^>]*>", '<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1024" height="1024" viewBox="0 0 1600 1600" role="img" aria-label="Mental Model First — The Untangling">', master, count=1)
    expected = re.sub(r"<title.*?</desc>", '<rect width="1600" height="1600" fill="#0B0F14"/>', expected, count=1, flags=re.S)
    expected = expected.replace('<g id="untangling-mark">', '<g id="untangling-mark" transform="translate(32.5 507.5)">')
    if ET.canonicalize(xml_data=icon.decode("utf-8"), strip_text=True) != ET.canonicalize(xml_data=expected, strip_text=True):
        raise ValueError("Plugin icon differs from canonical square mark")
    svg = ET.fromstring(icon)
    if svg.get("width") != "1024" or svg.get("height") != "1024":
        raise ValueError("Plugin icon dimensions mismatch")
    return {**files, **skill_plugin_files, PLUGIN_MANIFEST: raw, PLUGIN_ICON: icon, PLUGIN_LOGO: logo}

def build(root, out):
    manifest_path = root / "manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    names = manifest["skill_files"]
    if len(names) != len(EXPECTED) or set(names) != EXPECTED:
        raise ValueError("Manifest inventory mismatch")
    if manifest["skill_root"] != "skills/mental-model-first" or manifest["entry_point"] != "skills/mental-model-first/SKILL.md":
        raise ValueError("Unexpected skill root or entry point")
    actual = {p.relative_to(root).as_posix() for p in (root / manifest["skill_root"]).rglob("*") if p.is_file() or p.is_symlink()}
    if actual != EXPECTED | PLUGIN_SKILL_FILES:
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
    # Native packaging does not impose a legacy Project character limit.
    body.decode("utf-8")
    front = match.group(1).decode("utf-8")
    name = re.search(r"^name: ([a-z0-9-]+)$", front, re.M)
    description = re.search(r"^description: (.+)$", front, re.M)
    if not name or name.group(1) != manifest["name"] or len(name.group(1)) > 64:
        raise ValueError("Skill name mismatch or invalid length")
    if not description or not 0 < len(description.group(1).strip()) <= 200:
        raise ValueError("Skill description exceeds shared compatibility limit")
    out.mkdir(parents=True, exist_ok=True)
    native = {name.removeprefix("skills/"): content for name, content in files.items()}
    refs = {name.removeprefix("skills/mental-model-first/"): content for name, content in files.items() if "/references/" in name}
    archive(out / "mental-model-first.zip", native)
    plugin = plugin_entries(root, manifest, files)
    archive(out / PLUGIN_OUTPUT, plugin)
    archive(out / "references.zip", refs)
    (out / "project-instructions.md").write_bytes(body)
    (out / "manifest.json").write_bytes(manifest_path.read_bytes())
    archive(out / "setup-bundle.zip", {**plugin, "manifest.json": manifest_path.read_bytes(), "project-instructions.md": body, "recommendations.json": (root / "recommendations.json").read_bytes(), **{name: (root / name).read_bytes() for name in ("DISCOVERY.md", "INSTALL.md", "compatibility/PROTOCOL.md", "compatibility/chatgpt.json", "compatibility/claude.json", "compatibility/gemini.json", "installation/chatgpt.md", "installation/claude.md", "installation/gemini.md", "installation/packaging.md", "installation/web-quickstart.md")}})
    outputs = ["mental-model-first.zip", "references.zip", "project-instructions.md", "manifest.json", "setup-bundle.zip", PLUGIN_OUTPUT]
    if set(manifest["artifact_build"]["outputs"]) != set(outputs) | {"SHA256SUMS.txt"}:
        raise ValueError("Artifact output inventory mismatch")
    (out / "SHA256SUMS.txt").write_text("".join(f"{hashlib.sha256((out / name).read_bytes()).hexdigest()}  {name}\n" for name in sorted(outputs)), encoding="utf-8")
    print("Verified skill inventory, versions and archive contents:", manifest["skill_version"], manifest["distribution_revision"])

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=ROOT / "dist")
    args = parser.parse_args()
    build(ROOT, args.output)
, agent_metadata, re.M)
    if not description_match or not 25 <= len(description_match.group(1)) <= 64:
        raise ValueError("ChatGPT skill short_description must be 25–64 characters")
    skill_short_description = description_match.group(1)
    expected_agent_metadata = '\n'.join((
        "interface:",
        '  display_name: "Mental Model First"',
        f'  short_description: "{skill_short_description}"',
        '  icon_small: "./assets/icon.png"',
        '  icon_large: "./assets/icon.png"',
        '  brand_color: "#00E5D6"',
    )) + "\n"
    if agent_metadata != expected_agent_metadata:
        raise ValueError("ChatGPT skill presentation metadata mismatch")
    # The approved square plugin icon uses the canonical master with a 2.5% leftward optical-centering offset (40 px on the 1600 px canvas).
    master = (root / MASTER_VECTOR).read_text(encoding="utf-8")
    expected = re.sub(r"<svg[^>]*>", '<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1024" height="1024" viewBox="0 0 1600 1600" role="img" aria-label="Mental Model First — The Untangling">', master, count=1)
    expected = re.sub(r"<title.*?</desc>", '<rect width="1600" height="1600" fill="#0B0F14"/>', expected, count=1, flags=re.S)
    expected = expected.replace('<g id="untangling-mark">', '<g id="untangling-mark" transform="translate(32.5 507.5)">')
    if ET.canonicalize(xml_data=icon.decode("utf-8"), strip_text=True) != ET.canonicalize(xml_data=expected, strip_text=True):
        raise ValueError("Plugin icon differs from canonical square mark")
    svg = ET.fromstring(icon)
    if svg.get("width") != "1024" or svg.get("height") != "1024":
        raise ValueError("Plugin icon dimensions mismatch")
    return {**files, **skill_plugin_files, PLUGIN_MANIFEST: raw, PLUGIN_ICON: icon, PLUGIN_LOGO: logo}

def build(root, out):
    manifest_path = root / "manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    names = manifest["skill_files"]
    if len(names) != len(EXPECTED) or set(names) != EXPECTED:
        raise ValueError("Manifest inventory mismatch")
    if manifest["skill_root"] != "skills/mental-model-first" or manifest["entry_point"] != "skills/mental-model-first/SKILL.md":
        raise ValueError("Unexpected skill root or entry point")
    actual = {p.relative_to(root).as_posix() for p in (root / manifest["skill_root"]).rglob("*") if p.is_file() or p.is_symlink()}
    if actual != EXPECTED | PLUGIN_SKILL_FILES:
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
    # Native packaging does not impose a legacy Project character limit.
    body.decode("utf-8")
    front = match.group(1).decode("utf-8")
    name = re.search(r"^name: ([a-z0-9-]+)$", front, re.M)
    description = re.search(r"^description: (.+)$", front, re.M)
    if not name or name.group(1) != manifest["name"] or len(name.group(1)) > 64:
        raise ValueError("Skill name mismatch or invalid length")
    if not description or not 0 < len(description.group(1).strip()) <= 200:
        raise ValueError("Skill description exceeds shared compatibility limit")
    out.mkdir(parents=True, exist_ok=True)
    native = {name.removeprefix("skills/"): content for name, content in files.items()}
    refs = {name.removeprefix("skills/mental-model-first/"): content for name, content in files.items() if "/references/" in name}
    archive(out / "mental-model-first.zip", native)
    plugin = plugin_entries(root, manifest, files)
    archive(out / PLUGIN_OUTPUT, plugin)
    archive(out / "references.zip", refs)
    (out / "project-instructions.md").write_bytes(body)
    (out / "manifest.json").write_bytes(manifest_path.read_bytes())
    archive(out / "setup-bundle.zip", {**plugin, "manifest.json": manifest_path.read_bytes(), "project-instructions.md": body, "recommendations.json": (root / "recommendations.json").read_bytes(), **{name: (root / name).read_bytes() for name in ("DISCOVERY.md", "INSTALL.md", "compatibility/PROTOCOL.md", "compatibility/chatgpt.json", "compatibility/claude.json", "compatibility/gemini.json", "installation/chatgpt.md", "installation/claude.md", "installation/gemini.md", "installation/packaging.md", "installation/web-quickstart.md")}})
    outputs = ["mental-model-first.zip", "references.zip", "project-instructions.md", "manifest.json", "setup-bundle.zip", PLUGIN_OUTPUT]
    if set(manifest["artifact_build"]["outputs"]) != set(outputs) | {"SHA256SUMS.txt"}:
        raise ValueError("Artifact output inventory mismatch")
    (out / "SHA256SUMS.txt").write_text("".join(f"{hashlib.sha256((out / name).read_bytes()).hexdigest()}  {name}\n" for name in sorted(outputs)), encoding="utf-8")
    print("Verified skill inventory, versions and archive contents:", manifest["skill_version"], manifest["distribution_revision"])

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=ROOT / "dist")
    args = parser.parse_args()
    build(ROOT, args.output)
