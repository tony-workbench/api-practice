"""Exercises on lists of HTTP status codes. Nothing here makes a network request.

Inputs are assumed to be well formed: records are (endpoint, int status) pairs
and statuses are ints. Apart from `needed`, input is not validated.
"""

from __future__ import annotations

from collections.abc import Iterable


def count_failures(records: Iterable[tuple[str, int]]) -> dict[str, int]:
    """Return {endpoint: number of records with status 400 or higher}."""
    counts: dict[str, int] = {}

    for endpoint, status in records:
        if status >= 400:
            counts[endpoint] = counts.get(endpoint, 0) + 1

    return counts


def api_error_summary(records: Iterable[tuple[str, int]]) -> list[tuple[str, int]]:
    """Return (endpoint, failure count) pairs, most failures first, ties by name."""
    counts = count_failures(records)
    return sorted(counts.items(), key=lambda item: (-item[1], item[0]))


def recovery_index(statuses: Iterable[int], needed: int) -> int:
    """Return the index where the first run of `needed` 2xx statuses ends, or -1.

    Raises ValueError when `needed` is less than 1, since an empty run has no end index.
    """
    if needed < 1:
        raise ValueError("needed must be at least 1")
    run = 0
    for index, status in enumerate(statuses):
        if 200 <= status < 300:
            run += 1
            if run == needed:
                return index
        else:
            run = 0
    return -1
