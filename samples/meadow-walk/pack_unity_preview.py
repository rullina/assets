"""Build the Meadow Walk import ZIP locally, without Unity or dependencies."""
import argparse
import hashlib
from io import BytesIO
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

from generate import emit
from unity.check_model_source import check

SAMPLE = Path(__file__).resolve().parent
SCRIPTS = ("MeadowWalkTour.cs", "Editor/MeadowWalkModelImport.cs", "Editor/MeadowWalkPreview.cs")
SOURCE_FILES = ("README.md", "check_model_source.py", "Assets/MeadowWalk.meta",
                "Assets/MeadowWalk/Editor.meta") + tuple(
    "Assets/MeadowWalk/" + script + suffix for script in SCRIPTS for suffix in ("", ".meta"))
MODEL = "Assets/MeadowWalk/meadow-walk.gltf"


def package(destination):
    destination = Path(destination)
    if destination.suffix.lower() != ".zip":
        raise ValueError("Choose a new output filename ending in .zip.")
    if destination.exists():
        raise FileExistsError("Output exists; choose a different filename.")
    # Allowlist the archive. Never copy other contents of the user's project.
    entries = {name: (SAMPLE / "unity" / name).read_bytes() for name in SOURCE_FILES}
    with TemporaryDirectory() as tmp:
        emit(tmp)
        asset = Path(tmp) / "meadow-walk.gltf"
        check(asset)
        entries[MODEL] = asset.read_bytes()
    output = BytesIO()
    with ZipFile(output, "w") as archive:
        for name, payload in sorted(entries.items()):
            info = ZipInfo(name, (2026, 1, 1, 0, 0, 0))
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            archive.writestr(info, payload, compress_type=ZIP_DEFLATED, compresslevel=9)
    with ZipFile(output) as archive:
        if archive.testzip() is not None or any(archive.read(k) != v for k,v in entries.items()):
            raise ValueError("Final archive failed content verification.")
    payload = output.getvalue()
    # Exclusive even if another process created the destination during packaging.
    with destination.open("xb") as target:
        target.write(payload)
    return len(entries), len(payload), hashlib.sha256(payload).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path, help="a new .zip file in an existing directory")
    args = parser.parse_args()
    try:
        count, size, digest = package(args.destination)
    except (OSError, ValueError, RuntimeError) as exc:
        parser.exit(1, f"Could not build Meadow Walk ZIP: {exc}\n")
    print(f"{args.destination}: {count} files, {size} bytes, SHA-256 {digest}")


if __name__ == "__main__":
    main()
