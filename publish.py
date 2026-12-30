"""Publish only the fixed mod set from a clean, pushed main branch."""
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import tomllib
import zipfile

repo = "joshcarterky/dirt-town-mods"
gh = shutil.which("gh") or r"C:\Program Files\GitHub CLI\gh.exe"
asset = "DirtTown-Mods-27535554.zip"
folders = {"BigBang", "LongView", "PushHUD", "Toolbox", "big-crew"}
files = {f"mods/{folder}/mod.toml" for folder in folders}
files.update(["mods/BigBang/BigBang.dll", "mods/LongView/LongView.dll", "mods/PushHUD/PushHUD.dll",
              "mods/Toolbox/Toolbox.dll", "mods/big-crew/BigCrew.dll", "LICENSE.txt"])


def run(*args):
    return subprocess.check_output(args, text=True).strip()


def publish(version, notes):
    if not re.fullmatch(r"[0-9]{1,6}\.[0-9]{1,6}\.[0-9]{1,6}", version):
        sys.exit("Use a numeric version like 1.0.1")
    head = run("git", "rev-parse", "HEAD")
    if run("git", "status", "--porcelain") or head != run(
            gh, "api", f"repos/{repo}/commits/main", "--jq", ".sha"):
        sys.exit("Commit and push main first.")
    if set(run("git", "ls-files", "mods", "LICENSE.txt").splitlines()) != files:
        sys.exit("Unexpected mod layout")
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / asset
        with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as archive:
            for name in sorted(files):
                data = subprocess.check_output(["git", "show", f"{head}:{name}"])
                if not 0 < len(data) <= 8388608:
                    sys.exit(f"Invalid size for {name}")
                if name.endswith(".toml"):
                    info = tomllib.loads(data.decode())
                    if info["loader"] != "4.1.7" or not info["version"]:
                        sys.exit(f"Check {name}")
                archive.writestr(name, data)
        if path.stat().st_size > 16777216:
            sys.exit("Pack too large")
        print(run(gh, "release", "create", "v"+version, str(path), "-R", repo,
                  "--target", head, "--title", "Dirt Town Mods "+version,
                  "--notes", notes, "--latest"))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit('Usage: python publish.py 1.0.1 "Release notes"')
    publish(*sys.argv[1:])
