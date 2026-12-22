"""Merge sort, built from scratch via divide and conquer: splits
the input in half recursively down to single elements (trivially
sorted), then merges adjacent sorted halves back together in
O(n) per merge, for O(n log n) total time - and, unlike quicksort,
guaranteed worst-case O(n log n) with no pathological input, plus
stability (equal elements keep their original relative order)."""

from __future__ import annotations

from typing import Callable, TypeVar

__all__ = ["merge_sort", "count_inversions"]

T = TypeVar("T")


def merge_sort(items: list[T], key: Callable[[T], object] | None = None) -> list[T]:
    """Returns a new sorted list; does not mutate `items`.

    `key`, if given, extracts the comparison value from each
    element (as in the builtin `sorted`), without changing what is
    actually stored and returned.

    The merge step is stable: when two elements compare equal
    under `key`, the one from the *left* half is always taken
    first (`<=` rather than `<` in the comparison), which is what
    preserves their original relative order from the input - the
    left half always held the earlier-indexed elements before the
    split.
    """
    key_fn = key if key is not None else (lambda x: x)

    if len(items) <= 1:
        return list(items)

    mid = len(items) // 2
    left = merge_sort(items[:mid], key)
    right = merge_sort(items[mid:], key)

    merged: list[T] = []
    i = j = 0
    while i < len(left) and j < len(right):
        if key_fn(left[i]) <= key_fn(right[j]):
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])

    return merged


def count_inversions(items: list) -> int:
    """Counts the number of inversions in `items` - pairs (i, j)
    with i < j but items[i] > items[j] - as a side effect of
    merge sort's merge step: whenever an element from the *right*
    half is taken before the left half is exhausted, it is smaller
    than every one of the left half's remaining elements, each of
    which contributes one inversion."""

    def sort_and_count(values: list) -> tuple[list, int]:
        if len(values) <= 1:
            return list(values), 0

        mid = len(values) // 2
        left, left_inversions = sort_and_count(values[:mid])
        right, right_inversions = sort_and_count(values[mid:])

        merged = []
        inversions = left_inversions + right_inversions
        i = j = 0
        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                merged.append(left[i])
                i += 1
            else:
                merged.append(right[j])
                j += 1
                inversions += len(left) - i
        merged.extend(left[i:])
        merged.extend(right[j:])

        return merged, inversions

    _, total = sort_and_count(items)
    return total
