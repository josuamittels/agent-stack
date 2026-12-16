import json


def valid_size(size):
    return isinstance(size, list) and len(size) == 2 and all(
        type(axis) is int and axis > 0 for axis in size
    )


def check_targets(record):
    expected = record["evidence"]["target_sizes"]
    observed = {}
    errors = []
    try:
        plan = json.loads(record["outputs"]["main"])
        if plan["schema_version"] != 2:
            raise ValueError("Expected a version 2 spec")
        jobs = plan["jobs"]
        if not isinstance(jobs, list):
            raise ValueError("Expected a job array")
        seen = set()
        for job in jobs:
            path = job["path"]
            if path.casefold() in seen:
                errors.append(f"Duplicate path {path}")
            if not isinstance(job["depends_on"], list):
                raise ValueError("Expected a dependency array")
            for dependency in job["depends_on"]:
                if dependency not in observed:
                    errors.append(f"{path} requires earlier job {dependency}")
            if not valid_size(job["size"]):
                errors.append(f"Invalid dimensions for {path}")
            observed[path] = job["size"]
            composition = job["composition"]
            if composition is not None:
                bindings = composition["bindings"]
                if not bindings or {row["consumer"] for row in bindings} != set(job["consumers"]):
                    errors.append(f"Incomplete host coverage for {path}")
                frame = composition["frame_size"]
                if not valid_size(frame) or any(axis % step for axis, step in zip(job["size"], frame)):
                    errors.append(f"Invalid frame grid for {path}")
                for binding in bindings:
                    host = binding["host_path"]
                    if host in expected and host not in job["depends_on"]:
                        errors.append(f"{path} lacks a dependency on redrawn host {host}")
            seen.add(path.casefold())
    except (AttributeError, KeyError, TypeError, ValueError) as error:
        errors.append(str(error))
    status = "unverified"
    if isinstance(expected, dict) and all(valid_size(size) for size in expected.values()):
        status = "pass" if observed == expected and not errors else "fail"
    return {
        "status": status,
        "step": "Compare ordered jobs with independently resolved texture targets",
        "aspect": "Unique paths, canvas sizes and dependency order",
        "expected": expected,
        "observed": {"sizes": observed, "errors": errors},
        "evidence": ["/outputs/main", "/evidence/target_sizes"],
    }
