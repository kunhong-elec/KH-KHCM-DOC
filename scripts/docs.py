"""Check published PDFs, or refresh the current copies with --update (Python 3.8+)."""

import argparse
import hashlib
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / "doc"
SUMS = ROOT / "SHA256SUMS"
TITLES = ("Datasheet", "Product Brief")


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--update", action="store_true", help="refresh current PDFs and SHA256SUMS")
    args = parser.parse_args()

    # Previously published archives must remain byte-for-byte identical.
    if SUMS.exists():
        for line in SUMS.read_text(encoding="utf-8").splitlines():
            expected, name = line.split("  ", 1)
            path = ROOT / name
            if path.parent == DOC and (not path.is_file() or digest(path) != expected):
                raise SystemExit(f"Missing or modified archive: {name}")

    hashes = {}
    copies = {}
    for title in TITLES:
        versions = {}
        prefix = f"KHCM100-Series-{title}-ZH-CN-V"
        for path in DOC.glob(prefix + "*.pdf"):
            match = re.fullmatch(r"(\d+)\.(\d+)-\d{6}\.pdf", path.name[len(prefix):])
            if not match or not path.read_bytes().startswith(b"%PDF-"):
                raise SystemExit(f"Invalid PDF or filename: {path.name}")
            version = tuple(map(int, match.groups()))
            if version in versions:
                raise SystemExit(f"Duplicate revision: {path.name}")
            versions[version] = path
            hashes[path] = digest(path)
        if not versions:
            raise SystemExit(f"No archived {title} found")
        source = versions[max(versions)]
        target = DOC / "KHCM100" / f"KHCM100-{title.replace(' ', '-')}-ZH.pdf"
        copies[target] = source
        hashes[target] = hashes[source]

    manifest = "".join(
        f"{hashes[path]}  {path.relative_to(ROOT).as_posix()}\n" for path in sorted(hashes, key=str)
    )
    for target, source in copies.items():
        if not target.is_file() or digest(target) != hashes[source]:
            if not args.update:
                raise SystemExit(f"Out of date: {target.name}")
            target.parent.mkdir(exist_ok=True)
            target.write_bytes(source.read_bytes())
        print(f"{target.name} <- {source.name}")
    if args.update:
        SUMS.write_bytes(manifest.encode("utf-8"))
    elif not SUMS.exists() or SUMS.read_text(encoding="utf-8") != manifest:
        raise SystemExit("SHA256SUMS is out of date")
    print(f"Verified {len(hashes)} PDFs.")


if __name__ == "__main__":
    main()
