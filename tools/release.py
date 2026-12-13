#!/usr/bin/env python3
"""Build everything a skill release needs, the same way every time.

    python3 tools/release.py receipts-for-taxes            # build only
    python3 tools/release.py receipts-for-taxes --publish  # build, tag, push, GitHub release

It checks that the version in CHANGELOG.md, plugin.json and marketplace.json agree, then:
  - builds dist/<skill>-v<version>.zip (the skill folder, the same bytes on every build)
  - writes releases/<skill>-v<version>.md (that version's changelog entry plus install steps),
    unless that file already exists: edit it by hand and it stays edited (--new-notes rewrites it)
Commit the release notes; the zip is attached to the GitHub release, not committed.
"""
import json, re, subprocess, sys, zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO = "danieleugenewilliams/cc4nc-skills"
STAMP = (2026, 1, 1, 0, 0, 0)  # fixed so the same files always make the same zip


def fail(msg):
    sys.exit(f"release: {msg}")


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    publish = "--publish" in sys.argv
    new_notes = "--new-notes" in sys.argv
    if len(args) != 1:
        fail("usage: tools/release.py <skill-name> [--publish]")
    name = args[0]
    found = list(ROOT.glob(f"plugins/*/skills/{name}/SKILL.md"))
    if len(found) != 1:
        fail(f"can't find plugins/*/skills/{name}/SKILL.md")
    skill = found[0].parent
    plugin_dir = skill.parent.parent
    plugin = json.loads((plugin_dir / ".claude-plugin/plugin.json").read_text())
    market = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())

    changelog = (skill / "CHANGELOG.md").read_text()
    m = re.search(r"^## (\d+\.\d+\.\d+) \((\d{4}-\d{2}-\d{2})\)\n(.*?)(?=^## |\Z)", changelog, re.M | re.S)
    if not m:
        fail("CHANGELOG.md has no '## X.Y.Z (YYYY-MM-DD)' entry")
    version, date, entry = m.group(1), m.group(2), m.group(3).strip()
    listed = next((p for p in market["plugins"] if p["name"] == plugin["name"]), None)
    versions = {"CHANGELOG.md": version, "plugin.json": plugin.get("version"),
                "marketplace.json": listed and listed.get("version")}
    if len(set(versions.values())) != 1:
        fail(f"versions don't match: {versions}")
    tag = f"v{version}"

    files = sorted(p for p in skill.rglob("*") if p.is_file() and not p.name.startswith("."))
    zpath = ROOT / "dist" / f"{name}-{tag}.zip"
    zpath.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
        for p in files:
            info = zipfile.ZipInfo(f"{name}/{p.relative_to(skill).as_posix()}", STAMP)
            info.external_attr = (0o100755 if p.suffix == ".sh" else 0o100644) << 16
            info.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(info, p.read_bytes())

    notes = ROOT / "releases" / f"{name}-{tag}.md"
    notes.parent.mkdir(exist_ok=True)
    if new_notes or not notes.exists():
        notes.write_text(f"""# {name} {version} ({date})

{entry}

## Install

Read every file before you install. The skills library page's Share with Claude button writes a
prompt that has Claude read them with you first.

- **Claude desktop app:** download `{zpath.name}` below, add it as a skill in Claude's
  settings, and use it in Cowork with your folder connected.
- **Claude Code:**

  ```
  /plugin marketplace add {REPO}#{tag}
  /plugin install {plugin['name']}@{market['name']}
  ```

Files: https://github.com/{REPO}/tree/{tag}/{skill.relative_to(ROOT).as_posix()}
""")
    print(f"built {zpath.relative_to(ROOT)} ({len(files)} files); notes: {notes.relative_to(ROOT)}")
    tagged = subprocess.run(["git", "rev-parse", "-q", "--verify", f"refs/tags/{tag}"], cwd=ROOT,
                            capture_output=True).returncode == 0
    if tagged:
        print(f"{tag} is already tagged. To refresh its GitHub release:")
        print(f"  gh release upload {tag} {zpath.relative_to(ROOT)} --clobber")
        print(f"  gh release edit {tag} --notes-file {notes.relative_to(ROOT)}")
        return

    cmds = [["git", "add", "-A"],
            ["git", "commit", "-m", f"{name} {version}"],
            ["git", "tag", tag],
            ["git", "push", "origin", "HEAD", tag],
            ["gh", "release", "create", tag, str(zpath.relative_to(ROOT)), "--title",
             f"{name} {version}", "--notes-file", str(notes.relative_to(ROOT))]]
    if not publish:
        print("Next, or rerun with --publish:")
        for c in cmds:
            print("  " + " ".join(f'"{a}"' if " " in a else a for a in c))
        return
    for c in cmds:
        print("$ " + " ".join(c))
        subprocess.run(c, cwd=ROOT, check=True)


if __name__ == "__main__":
    main()
