"""Binary Search implementations (iterative, recursive, lower/upper bounds)."""

from typing import Sequence, TypeVar

T = TypeVar("T")


def binary_search(items: Sequence[T], target: T) -> int:
    """Return an index of `target` in sorted `items`, or -1 if not found.

    Time Complexity: O(log n)
    Space Complexity: O(1)
    """
    low = 0
    high = len(items) - 1
    while low <= high:
        mid = low + (high - low) // 2
        if items[mid] == target:
            return mid
        if items[mid] < target:  # type: ignore[operator]
            low = mid + 1
        else:
            high = mid - 1
    return -1


def binary_search_recursive(items: Sequence[T], target: T, low: int = 0, high: int | None = None) -> int:
    """Recursive Binary Search returning an index of `target`, or -1 if absent."""
    if high is None:
        high = len(items) - 1
    if low > high:
        return -1

    mid = low + (high - low) // 2
    if items[mid] == target:
        return mid
    if items[mid] < target:  # type: ignore[operator]
        return binary_search_recursive(items, target, mid + 1, high)
    return binary_search_recursive(items, target, low, mid - 1)


def lower_bound(items: Sequence[T], target: T) -> int:
    """Return the first index `i` where `items[i] >= target` (or `len(items)`)."""
    low, high = 0, len(items)
    while low < high:
        mid = low + (high - low) // 2
        if items[mid] < target:  # type: ignore[operator]
            low = mid + 1
        else:
            high = mid
    return low


def upper_bound(items: Sequence[T], target: T) -> int:
    """Return the first index `i` where `items[i] > target` (or `len(items)`)."""
    low, high = 0, len(items)
    while low < high:
        mid = low + (high - low) // 2
        if items[mid] <= target:  # type: ignore[operator]
            low = mid + 1
        else:
            high = mid
    return low


if __name__ == "__main__":
    data = [1, 3, 3, 5, 7, 9]
    print("Index of 5:", binary_search(data, 5))
    print("Bounds of 3:", lower_bound(data, 3), upper_bound(data, 3))
