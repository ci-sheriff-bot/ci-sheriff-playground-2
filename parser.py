def parse_int_list(text: str):
    """Parse comma-separated integers."""
    parts = text.split(",")
    return [int(p) for p in parts]
