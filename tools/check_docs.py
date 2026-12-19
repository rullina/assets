"""Check inline links to local files in tracked Markdown documents, offline."""

import posixpath
import re
import subprocess
from pathlib import Path
from urllib.parse import unquote, urlsplit


def main():
    root = Path(__file__).resolve().parents[1]
    tracked = subprocess.check_output(["git", "ls-files", "-z"], cwd=root)
    files = set(tracked.decode("utf-8").split("\0")) - {""}
    targets = files | {parent.as_posix() for name in files for parent in Path(name).parents}
    errors = []
    checked = 0
    for name in sorted(files):
        if not name.lower().endswith(".md"):
            continue
        text = (root / name).read_text(encoding="utf-8")
        fence = None
        for number, line in enumerate(text.splitlines(), 1):
            marker = line.lstrip()[:3]
            if marker in ("~~~", "```") and fence in (None, marker):
                fence = None if fence else marker
                continue
            if fence:
                continue
            for raw in re.findall(r"\]\((<[^>]+>|[^()\s]+)(?:\s+\"[^\"]*\")?\)", line):
                url = urlsplit(raw.strip("<>"))
                if url.scheme or url.netloc or not url.path or url.path.startswith("/"):
                    continue
                checked += 1
                dest = posixpath.normpath(posixpath.join(posixpath.dirname(name), unquote(url.path)))
                if dest not in targets:
                    errors.append(f"{name}:{number}: missing link target {dest}")
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"Checked {checked} local Markdown links.")


if __name__ == "__main__":
    main()
