from __future__ import annotations


def parse_int_list(text):
    if text is None:
        raise ValueError("Input cannot be None")
    s = str(text).strip()
    if s == "":
        return []
    parts = [p.strip() for p in s.split(",")]
    out = []
    for p in parts:
        if p == "":
            continue
        try:
            out.append(int(p))
        except Exception:
            raise ValueError(f"Invalid integer: {p}")
    return out
