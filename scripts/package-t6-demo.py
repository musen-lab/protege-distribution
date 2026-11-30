#!/usr/bin/env python3
"""Combine pinned desktop archives and plugin jars into the T6 test release."""
import argparse
import copy
import hashlib
import io
import json
from pathlib import Path
import subprocess
import tarfile
import zipfile

ROOT = "Protege-6.0.0-alpha-1-T6-AI-KGCL-preview"
OLD_ROOT = "Protege-6.0.0-alpha-1"
BASE = "protege-6.0.0-alpha-1"


def digest(data):
    return hashlib.sha256(data).hexdigest()


def add_zip(archive, name, data, mode=0o644):
    info = zipfile.ZipInfo(name, (2026, 11, 30, 0, 0, 0))
    info.create_system = 3
    info.external_attr = (0o100000 | mode) << 16
    info.compress_type = zipfile.ZIP_DEFLATED
    archive.writestr(info, data)


def add_tar(archive, name, data):
    info = tarfile.TarInfo(name)
    info.size = len(data)
    info.mode = 0o644
    info.mtime = 1795996800
    archive.addfile(info, io.BytesIO(data))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workspace", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    here = Path(__file__).resolve().parent.parent
    manifest = json.loads((here / "t6-demo/sources.json").read_text())
    sources = {source["name"]: source for source in manifest["sources"]}
    for source in sources.values():
        checkout = args.workspace / source["checkout"]
        actual = subprocess.check_output(["git", "-C", str(checkout), "rev-parse", "HEAD"], text=True).strip()
        if actual != source["commit"]:
            raise SystemExit(f"Wrong source revision in {checkout}: {actual}")
        # Ignore untracked build outputs, but never publish an uncommitted source edit.
        subprocess.run(["git", "-C", str(checkout), "diff", "--exit-code", "HEAD"], check=True, stdout=subprocess.DEVNULL)
    desktop = args.workspace / sources["protege"]["checkout"] / "protege-desktop/target"
    plugins = {}
    for key in ("model", "chat", "ui", "kgcl"):
        folder = args.workspace / sources[key]["checkout"]
        jar = folder / "target" / f"{folder.name}-0.1.0-SNAPSHOT.jar"
        plugins[jar.name] = jar.read_bytes()
    inputs = {platform: desktop / f"{BASE}-{platform}{'.tar.gz' if platform == 'linux' else '.zip'}"
              for platform in ("mac", "win", "linux", "platform-independent")}
    manifest["base_archives_sha256"] = {p.name: digest(p.read_bytes()) for p in inputs.values()}
    manifest["plugin_jars_sha256"] = {name: digest(data) for name, data in plugins.items()}
    additions = {name: (here / "t6-demo" / name).read_bytes()
                 for name in ("README.txt", "pizza.owl", "demo-changes.kgcl")}
    additions["BUILD-INFO.json"] = (json.dumps(manifest, indent=2) + "\n").encode()
    args.output.mkdir(parents=True, exist_ok=True)
    assets = []
    for platform, source in inputs.items():
        extension = ".tar.gz" if platform == "linux" else ".zip"
        label = {"mac": "mac-arm64", "win": "win-x64", "linux": "linux-x64"}.get(platform, platform)
        target = args.output / f"{ROOT}-{label}{extension}"
        plugin_folder = f"{ROOT}/" + ("Protégé.app/Contents/plugins/" if platform == "mac" else "plugins/")
        extra = {f"{ROOT}/{name}": data for name, data in additions.items()}
        extra.update({plugin_folder + name: data for name, data in plugins.items()})
        if platform == "linux":
            with tarfile.open(source) as incoming, tarfile.open(target, "w:gz") as outgoing:
                for item in incoming:
                    original = copy.copy(item)
                    original.name = ROOT + item.name[len(OLD_ROOT):]
                    if original.linkname.startswith(OLD_ROOT + "/"):
                        original.linkname = ROOT + original.linkname[len(OLD_ROOT):]
                    outgoing.addfile(original, incoming.extractfile(item) if item.isfile() else None)
                for name, data in extra.items():
                    add_tar(outgoing, name, data)
            with tarfile.open(target) as built:
                for name, data in extra.items():
                    assert digest(built.extractfile(name).read()) == digest(data), name
        else:
            with zipfile.ZipFile(source) as incoming, zipfile.ZipFile(target, "w", compression=zipfile.ZIP_DEFLATED) as outgoing:
                for item in incoming.infolist():
                    info = copy.copy(item)
                    info.filename = ROOT + item.filename[len(OLD_ROOT):]
                    outgoing.writestr(info, incoming.read(item))
                for name, data in extra.items():
                    add_zip(outgoing, name, data)
            with zipfile.ZipFile(target) as built:
                assert built.testzip() is None, target
                for name, data in extra.items():
                    assert digest(built.read(name)) == digest(data), name
        assets.append(target)
        print(f"Verified {target.name}: {target.stat().st_size:,} bytes", flush=True)
    for name in ("README.txt", "BUILD-INFO.json"):
        target = args.output / name
        target.write_bytes(additions[name])
        assets.append(target)
    (args.output / "SHA256SUMS.txt").write_text("".join(f"{digest(p.read_bytes())}  {p.name}\n" for p in assets))


if __name__ == "__main__":
    main()
