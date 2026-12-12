#!/usr/bin/env python3
"""Rank supplied backward-reference records without retrieval or model calls."""
from pathlib import Path
import argparse
import json
from literature_common import dump, load, publish, require
from literature_shared import graph


def rank_inventory(inventory, output, replace=False):
    ranked = graph(load(inventory)["sources"])
    path = Path(output)
    if path.exists():
        previous = load(path)
        require(isinstance(previous, dict), "Citation candidate artifact must be an object")
        if previous.get("status") != "pending":
            require(previous.get("initial_source_ids") == ranked["initial_source_ids"], "Initial pool is frozen; do not add or relabel expansion seeds")
        else:
            # The initialized pending scaffold is the only implicit replacement.
            require(previous == {"schema_version": 1, "status": "pending", "initial_source_ids": [], "candidates": [], "limits": []}, "Modified pending ranking scaffold; use explicit replacement")
            return {"outputs": publish({path: dump(ranked)}, replace=True), "candidates": len(ranked["candidates"])}
    return {"outputs": publish({path: dump(ranked)}, replace=replace), "candidates": len(ranked["candidates"])}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--inventory', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--replace', action='store_true')
    args = parser.parse_args(argv)
    try:
        print(json.dumps(rank_inventory(args.inventory, args.output, args.replace)))
        return 0
    except (OSError, ValueError, TypeError, KeyError) as error:
        print(json.dumps({'status': 'error', 'error': str(error)}))
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
