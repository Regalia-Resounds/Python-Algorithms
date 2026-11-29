"""Insertion Sort implementations (iterative and recursive)."""

from typing import Callable, Optional, TypeVar

T = TypeVar("T")


def insertion_sort(items: list[T], key: Optional[Callable[[T], object]] = None) -> list[T]:
    """Sort `items` in place using iterative Insertion Sort and return it.

    Time Complexity: O(n^2) worst/average, O(n) best (already sorted)
    Space Complexity: O(1)
    """
    key_fn = key if key is not None else (lambda x: x)

    for i in range(1, len(items)):
        current = items[i]
        current_key = key_fn(current)
        j = i - 1
        while j >= 0 and current_key < key_fn(items[j]):
            items[j + 1] = items[j]
            j -= 1
        items[j + 1] = current

    return items


def insertion_sort_recursive(items: list[T], n: Optional[int] = None) -> list[T]:
    """Sort the first `n` elements of `items` in place recursively.

    Time Complexity: O(n^2)
    Space Complexity: O(n) call stack
    """
    if n is None:
        n = len(items)
    if n <= 1:
        return items

    insertion_sort_recursive(items, n - 1)
    last = items[n - 1]
    j = n - 2
    while j >= 0 and last < items[j]:  # type: ignore[operator]
        items[j + 1] = items[j]
        j -= 1
    items[j + 1] = last
    return items


if __name__ == "__main__":
    vector = [2, 3, 6, 4, 1]
    print("Iterative:", insertion_sort(vector.copy()))
    print("Recursive:", insertion_sort_recursive(vector.copy()))
