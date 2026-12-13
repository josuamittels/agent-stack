def check_portrait_aspect_ratio(record):
    ratio = record["constraints"]["aspect_ratio"]["value"]
    dimensions = record["evidence"]["image_dimensions"]
    measured = (
        [dimensions.get("width"), dimensions.get("height")]
        if isinstance(dimensions, dict)
        else None
    )

    def is_positive_integer_pair(value):
        return (
            isinstance(value, list)
            and len(value) == 2
            and all(type(term) is int and term > 0 for term in value)
        )

    status = "unverified"
    if is_positive_integer_pair(ratio) and is_positive_integer_pair(measured):
        width, height = measured
        ratio_width, ratio_height = ratio
        status = "pass" if width * ratio_height == height * ratio_width else "fail"

    return {
        "status": status,
        "step": "Compare measured image dimensions with the resolved aspect ratio",
        "aspect": "Portrait aspect ratio",
        "observed": measured,
        "expected": ratio,
        "evidence": ["/evidence/image_dimensions", "/constraints/aspect_ratio/value"],
    }
