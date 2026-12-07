"""Synthetic multi-task progress aggregator.

Input contract: ``aggregate_progress`` accepts a finite iterable of
``(total, completed)`` pairs. Each pair is validated by calling
``task_progress(total, completed)``, so invalid input raises TypeError
(non-int or bool values) or ValueError (negative values, or
completed > total). Malformed pairs (not unpackable into two items) raise
the usual unpacking error.

Zero-total semantics: a task with total == 0 counts toward ``task_count``
but is never counted in ``completed_task_count``. A task is completed only
if it is nonempty (total > 0) and completed == total.

Overall progress is weighted: ``task_progress`` is called on the summed
totals and completed values, not on an average of per-task percentages.
"""

from synthetic.task_progress import task_progress


def aggregate_progress(tasks) -> dict:
    task_count = 0
    completed_task_count = 0
    total = 0
    completed = 0
    for task_total, task_completed in tasks:
        result = task_progress(task_total, task_completed)
        task_count += 1
        if result["total"] > 0 and result["completed"] == result["total"]:
            completed_task_count += 1
        total += result["total"]
        completed += result["completed"]
    overall = task_progress(total, completed)
    return {
        "task_count": task_count,
        "completed_task_count": completed_task_count,
        "total": overall["total"],
        "completed": overall["completed"],
        "remaining": overall["remaining"],
        "percent": overall["percent"],
    }
