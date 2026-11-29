"""Quick Sort implementation (in-place median-of-three Lomuto partition)."""

from typing import Callable, Optional, TypeVar

T = TypeVar("T")


def quick_sort(items: list[T], key: Optional[Callable[[T], object]] = None) -> list[T]:
    """Sort `items` in place using Quick Sort and return it.

    Time Complexity: O(n log n) average, O(n^2) worst
    Space Complexity: O(log n) average call stack
    """
    if len(items) <= 1:
        return items

    key_fn = key if key is not None else (lambda x: x)
    _quick_sort_range(items, 0, len(items) - 1, key_fn)
    return items


def _quick_sort_range(items: list[T], low: int, high: int, key_fn: Callable[[T], object]) -> None:
    if low < high:
        pivot_idx = _partition(items, low, high, key_fn)
        _quick_sort_range(items, low, pivot_idx - 1, key_fn)
        _quick_sort_range(items, pivot_idx + 1, high, key_fn)


def _partition(items: list[T], low: int, high: int, key_fn: Callable[[T], object]) -> int:
    mid = (low + high) // 2
    items[mid], items[high] = items[high], items[mid]
    pivot_key = key_fn(items[high])

    store = low
    for i in range(low, high):
        if key_fn(items[i]) <= pivot_key:  # type: ignore[operator]
            items[store], items[i] = items[i], items[store]
            store += 1
    items[store], items[high] = items[high], items[store]
    return store


if __name__ == "__main__":
    print("Sorted:", quick_sort([10, 7, 8, 9, 1, 5]))
