#!/usr/bin/env python3
"""Prepare a local copy of the original PhysicsLab v0.3 ZIP for Unity 6000.3.30f1."""

import argparse
from copy import copy
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
from shutil import copyfileobj
from tempfile import TemporaryDirectory
from zipfile import BadZipFile, ZipFile


SOURCE_SHA256 = "a05838f7735e28f4786c5a81faa7df425bde9870752cec305868079a8b3b781b"
PROJECT = "PhysicsLaboratory/"
MANIFEST = PROJECT + "Packages/manifest.json"
MODULES = ("com.unity.modules.imageconversion", "com.unity.modules.physics2d")

# Expected Unity API references in the original ZIP: material type, enum, animator comparison.
SCRIPT_COUNTS = {
    "RAHE.Motion.cs": (0, 0, 1),
    "RagdollHandler.Variables.cs": (2, 0, 0),
    "RagdollHandlerUtils.Colliders.cs": (1, 0, 0),
    "RagdollChainBone.cs": (3, 0, 0),
    "RagdollHandler.cs": (0, 0, 1),
    "RA2BasicJointsGenerator.cs": (1, 0, 0),
    "RA2PhysicallyAnimatedChain.cs": (1, 0, 2),
    "FEngineering.cs": (6, 2, 0),
    "GoreSimulatorInspector.cs": (1, 0, 0),
    "GoreSimulator.cs": (1, 0, 0),
    "SO_DefaultReferences.cs": (1, 0, 0),
    "RFMaterial.cs": (5, 1, 0),
    "RFPhysic.cs": (2, 0, 0),
}

# A constructor is a type reference. RayFire also has a method named PhysicMaterial.
MATERIAL = re.compile(rb"\b(new[ \t]+)PhysicMaterial\b|\bPhysicMaterial\b(?![ \t]*\()")
MATERIAL_COMBINE = re.compile(rb"\bPhysicMaterialCombine\b")
ANIMATOR_COMPARISON = re.compile(rb"(\bupdateMode[ \t]*==[ \t]*)AnimatorUpdateMode\.AnimatePhysics\b")


def source_edits(archive):
    manifest = json.loads(archive.read(MANIFEST))
    for module in MODULES:
        manifest["dependencies"][module] = "1.0.0"
    edits = {MANIFEST: (json.dumps(manifest, indent=2) + "\n").encode("utf-8")}

    scripts = {}
    for entry in archive.infolist():
        name = PurePosixPath(entry.filename).name
        if not entry.filename.startswith(PROJECT + "Assets/") or name not in SCRIPT_COUNTS:
            continue
        if name in scripts:
            raise ValueError(f"Multiple source entries named {name}")
        scripts[name] = entry

    missing = SCRIPT_COUNTS.keys() - scripts.keys()
    if missing:
        raise ValueError("Missing source entries: " + ", ".join(sorted(missing)))

    for name, entry in scripts.items():
        source = archive.read(entry)
        source, material_count = MATERIAL.subn(lambda m: (m[1] or b"") + b"PhysicsMaterial", source)
        source, combine_count = MATERIAL_COMBINE.subn(b"PhysicsMaterialCombine", source)
        source, animator_count = ANIMATOR_COMPARISON.subn(rb"\g<1>AnimatorUpdateMode.Fixed", source)
        if (material_count, combine_count, animator_count) != SCRIPT_COUNTS[name]:
            raise ValueError(f"Unexpected Unity API references in {name}")
        edits[entry.filename] = source
    return edits


def prepare(source, destination):
    with source.open("rb") as stream:
        digest = hashlib.sha256()
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
        if digest.hexdigest() != SOURCE_SHA256:
            raise ValueError(f"Expected the original PhysicsLab v0.3 ZIP (SHA-256 {SOURCE_SHA256})")
        stream.seek(0)

        with TemporaryDirectory(prefix="physicslab-", dir=destination.parent) as tmp:
            prepared = Path(tmp) / "prepared.zip"
            with ZipFile(stream) as original, ZipFile(prepared, "w") as output:
                edits = source_edits(original)
                output.comment = original.comment
                for entry in original.infolist():
                    # ZipFile mutates the output entry while writing and the input still needs it.
                    output_entry = copy(entry)
                    if entry.filename in edits:
                        output.writestr(output_entry, edits[entry.filename])
                    else:
                        with original.open(entry) as src, output.open(output_entry, "w") as dst:
                            copyfileobj(src, dst, length=1024 * 1024)

            with ZipFile(prepared) as output:
                incomplete = output.testzip()
                if incomplete is not None:
                    raise BadZipFile(f"Failed CRC check: {incomplete}")

            # Reserve a new path before publishing the verified ZIP on the same filesystem.
            with destination.open("xb"):
                pass
            try:
                prepared.replace(destination)
            except OSError:
                destination.unlink()
                raise

    return len(edits)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="original PhysicsLab v0.3 ZIP")
    parser.add_argument("destination", type=Path, help="new local ZIP path")
    args = parser.parse_args()
    try:
        updated = prepare(args.source, args.destination)
    except (OSError, ValueError, BadZipFile) as error:
        parser.exit(1, f"ERROR: {error}\n")
    print(f"Prepared {args.destination}. Updated {updated} entries and verified the ZIP CRC.")


if __name__ == "__main__":
    main()
