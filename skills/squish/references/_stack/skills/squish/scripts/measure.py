"""Read named UTF-8 files; report text size and optional offline token counts."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import sys
import tempfile


def count_text(text, raw, encoding=None):
    result = {
        "sha256": hashlib.sha256(raw).hexdigest(),
        "bytes": len(raw),
        "characters": len(text),
        "words": len(text.split()),
    }
    if encoding is not None:
        result["tokens"] = len(encoding.encode(text, disallowed_special=()))
    return result


def offline_encoding(name):
    # Replace the cache reader too: its default removes corrupt cache entries.
    import tiktoken
    import tiktoken.load

    def refuse_download(*args, **kwargs):
        raise ValueError("Tokenizer data is not cached locally; token count unavailable")

    def read_cached(blobpath, expected_hash=None):
        cache_dir = os.environ.get("TIKTOKEN_CACHE_DIR", os.environ.get("DATA_GYM_CACHE_DIR", str(Path(tempfile.gettempdir()) / "data-gym-cache")))
        if not cache_dir:
            return refuse_download()
        cache_path = Path(cache_dir) / hashlib.sha1(blobpath.encode()).hexdigest()
        try:
            data = cache_path.read_bytes()
        except OSError:
            return refuse_download()
        if expected_hash and hashlib.sha256(data).hexdigest() != expected_hash:
            raise ValueError("Tokenizer cache hash mismatch; token count unavailable")
        return data

    tiktoken.load.read_file = refuse_download
    tiktoken.load.read_file_cached = read_cached
    return tiktoken.get_encoding(name)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="+")
    parser.add_argument("--encoding", help="Explicit tiktoken encoding; requires local library and cached data")
    args = parser.parse_args()
    try:
        encoding = offline_encoding(args.encoding) if args.encoding else None
        paths = [Path(value).resolve(strict=True) for value in args.files]
        if len(set(paths)) != len(paths):
            raise ValueError("Each resolved file must be listed once")
        files = []
        for path in paths:
            raw = path.read_bytes()
            files.append({"path": str(path), **count_text(raw.decode("utf-8"), raw, encoding)})
        units = ["bytes", "characters", "words"] + (["tokens"] if encoding else [])
        print(json.dumps({
            "schema_version": 1,
            "method": {"encoding": args.encoding, "token_scope": "file_text_only" if encoding else "unavailable"},
            "files": files,
            "totals": {unit: sum(item[unit] for item in files) for unit in units},
        }, indent=2))
        return 0
    except (OSError, UnicodeError, ValueError, ImportError) as exc:
        print(str(exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
