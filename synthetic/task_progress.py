"""Synthetic task progress calculator."""


def _check(name, value):
    if isinstance(value, bool) or not isinstance(value, int):
        raise TypeError(f"{name} must be an int, got {type(value).__name__}")
    if value < 0:
        raise ValueError(f"{name} must be nonnegative")


def task_progress(total: int, completed: int) -> dict:
    _check("total", total)
    _check("completed", completed)
    if completed > total:
        raise ValueError("completed must not exceed total")
    percent = 0.0 if total == 0 else round(100 * completed / total, 2)
    return {
        "total": total,
        "completed": completed,
        "remaining": total - completed,
        "percent": percent,
    }
