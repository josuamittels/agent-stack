"""Compare ZIP payloads to a baseline and an exact scoped hash manifest."""
import argparse
import hashlib
import json
from pathlib import Path
from zipfile import ZipFile


def digest(stream):
    result = hashlib.sha256()
    for chunk in iter(lambda: stream.read(1024 * 1024), b""):
        result.update(chunk)
    return result.hexdigest()


def inventory(path):
    entries = {}
    with path.open("rb") as stream:
        archive = digest(stream)
        with ZipFile(stream) as pack:
            for info in pack.infolist():
                name = info.filename
                if (name in entries or name.startswith("/") or "\\" in name or ":" in name
                        or any(p in {"", ".", ".."} for p in name.rstrip("/").split("/"))
                        or (info.external_attr >> 16) & 0o170000 == 0o120000):
                    raise ValueError(f"unsafe or duplicate entry: {name}")
                with pack.open(info) as member:
                    entries[name] = digest(member)
    return {"sha256": archive, "entries": entries}


def verify(before, after, plan):
    if before["sha256"] != plan["baseline"]:
        raise ValueError("baseline changed")
    old, new = before["entries"], after["entries"]
    changes = {key: new.get(key) for key in old.keys() | new.keys() if old.get(key) != new.get(key)}
    if changes != plan["changes"]:
        raise ValueError(f"unexpected change set: {changes}")
    return changes


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("original", type=Path)
    parser.add_argument("candidate", type=Path, nargs="?")
    parser.add_argument("plan", type=Path, nargs="?")
    args = parser.parse_args()
    original = inventory(args.original)
    if bool(args.candidate) != bool(args.plan):
        parser.error("supply both candidate and plan")
    if args.plan:
        verify(original, inventory(args.candidate), json.loads(args.plan.read_text(encoding="utf-8")))
    print(json.dumps(original, sort_keys=True))
