#!/usr/bin/env python3
"""Read-only package preflight for a PhysicsLaboratory folder or release ZIP."""

import argparse
import json
from pathlib import Path
import re
import sys
from zipfile import BadZipFile, ZipFile

REQUIRED = {
    "com.unity.modules.imageconversion": "1.0.0",
    "com.unity.modules.physics2d": "1.0.0",
}
FILES = ("Packages/manifest.json", "ProjectSettings/ProjectVersion.txt")
LIMIT = 128 * 1024


def open_project(path):
    if path.is_dir():
        root = path if (path / FILES[0]).is_file() else path / "PhysicsLaboratory"
        result = []
        for name in FILES:
            with (root / name).open("rb") as stream:
                result.append(stream.read(LIMIT + 1))
    else:
        with ZipFile(path) as archive:
            result = []
            names = archive.namelist()
            for name in FILES:
                entry = "PhysicsLaboratory/" + name
                if names.count(entry) != 1:
                    raise ValueError(f"expected exactly one ZIP entry: {entry}")
                info = archive.getinfo(entry)
                if info.file_size > LIMIT:
                    raise ValueError(f"unexpectedly large project metadata: {entry}")
                result.append(archive.read(info))
    if any(len(item) > LIMIT for item in result):
        raise ValueError("unexpectedly large project metadata")
    return [item.decode("utf-8-sig") for item in result]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path, help="PhysicsLaboratory directory, its parent, or a release ZIP")
    parser.add_argument("--editor-version", default="6000.3.30f1")
    args = parser.parse_args()
    try:
        manifest, version = open_project(args.project)
        obj = json.loads(manifest)
        deps = obj.get("dependencies") if isinstance(obj, dict) else None
        if not isinstance(deps, dict):
            raise ValueError("manifest.json does not contain a dependencies object")
    except (OSError, ValueError, BadZipFile, RuntimeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    problems = []
    match = re.search(r"(?m)^m_EditorVersion:\s*(\S+)", version)
    actual = match[1] if match else "(not found)"
    if actual != args.editor_version:
        problems.append(f"Editor: expected {args.editor_version}, found {actual}")
    for package, required in REQUIRED.items():
        if deps.get(package) != required:
            problems.append(f"{package}: expected {required}, found {deps.get(package, '(missing)')}")
    if problems:
        for message in problems:
            print(f"ERROR: {message}", file=sys.stderr)
        return 1
    print(f"PASS: Unity {actual}; Image Conversion and Physics 2D declared.")
    print("This is a manifest check, not an Editor import or compilation test.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
