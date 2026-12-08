"""Synthetic interval merge utility (U4b)."""


def _validate(item):
    if not isinstance(item, (tuple, list)) or len(item) != 2:
        raise ValueError(f"interval must have exactly 2 items: {item!r}")
    start, end = item
    for v in (start, end):
        if isinstance(v, bool) or not isinstance(v, int):
            raise ValueError(f"interval bounds must be integers: {item!r}")
    if start > end:
        raise ValueError(f"start must be <= end: {item!r}")
    return start, end


def merge_intervals(intervals):
    """Merge overlapping/touching (start, end) intervals; return a new sorted list."""
    checked = sorted(_validate(i) for i in intervals)
    merged = []
    for start, end in checked:
        if merged and start <= merged[-1][1]:
            if end > merged[-1][1]:
                merged[-1] = (merged[-1][0], end)
        else:
            merged.append((start, end))
    return merged
