def valid_inventory(inventory):
    return isinstance(inventory, dict) and all(
        isinstance(path, str) and path
        and isinstance(size, list) and len(size) == 2
        and all(type(axis) is int and axis > 0 for axis in size)
        for path, size in inventory.items()
    )


def check_texture_sizes(record):
    expected = record["constraints"]["texture_sizes"]["value"]
    measured = record["evidence"]["exported_sizes"]
    status = "unverified"
    if valid_inventory(expected) and valid_inventory(measured):
        status = "pass" if measured == expected else "fail"
    return {
        "status": status,
        "step": "Compare the decoded delivery inventory with the planned texture inventory",
        "aspect": "Texture paths and full image dimensions",
        "observed": measured,
        "expected": expected,
        "evidence": ["/constraints/texture_sizes/value", "/evidence/exported_sizes"],
    }


def check_surface_coverage(record):
    expected = record["evidence"]["surface_targets"]
    results = record["evidence"]["surface_results"]
    status = "unverified"
    if isinstance(expected, dict) and isinstance(results, dict):
        if any(isinstance(row, dict) and "error" in row for row in results.values()):
            status = "fail"
        elif not expected and not results:
            status = "not_applicable"
        elif expected.keys() == results.keys() and all(
            isinstance(row, dict) and all(
                type(row.get(key)) is int and row[key] > 0 for key in ("frames", "bindings")
            ) for row in expected.values()
        ):
            status = "pass" if results == expected else "fail"
    return {
        "status": status,
        "step": "Compare the surface checker's decoded frame and host coverage with the spec",
        "aspect": "Decorated PNGs, exposed pixels and metadata",
        "expected": expected,
        "observed": results,
        "evidence": ["/evidence/surface_targets", "/evidence/surface_results"],
    }
