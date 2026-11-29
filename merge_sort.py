"""Merge Sort implementation."""

from typing import Callable, Optional, TypeVar

T = TypeVar("T")


def merge_sort(items: list[T], key: Optional[Callable[[T], object]] = None) -> list[T]:
    """Return a new sorted list using Merge Sort (stable).

    Time Complexity: O(n log n) in all cases
    Space Complexity: O(n)
    """
    if len(items) <= 1:
        return items.copy()

    key_fn = key if key is not None else (lambda x: x)
    mid = len(items) // 2
    left = merge_sort(items[:mid], key=key_fn)
    right = merge_sort(items[mid:], key=key_fn)
    return _merge(left, right, key_fn)


def _merge(left: list[T], right: list[T], key_fn: Callable[[T], object]) -> list[T]:
    merged: list[T] = []
    i = j = 0
    while i < len(left) and j < len(right):
        if key_fn(left[i]) <= key_fn(right[j]):  # type: ignore[operator]
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


if __name__ == "__main__":
    print("Sorted:", merge_sort([38, 27, 43, 3, 9, 82, 10]))
