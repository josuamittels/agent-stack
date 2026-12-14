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
    if expected and valid_inventory(expected) and valid_inventory(measured):
        status = "pass" if measured == expected else "fail"
    return {
        "status": status,
        "step": "Compare the decoded delivery inventory with the planned texture inventory",
        "aspect": "Texture paths and full image dimensions",
        "observed": measured,
        "expected": expected,
        "evidence": ["/constraints/texture_sizes/value", "/evidence/exported_sizes"],
    }
