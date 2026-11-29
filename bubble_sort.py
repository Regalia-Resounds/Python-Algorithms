"""Bubble Sort implementations.

Includes the front-placing variant (placing smallest elements at the start)
with early termination when the list is already sorted.
"""

from typing import Callable, Optional, TypeVar

T = TypeVar("T")


def bubble_sort(items: list[T], key: Optional[Callable[[T], object]] = None, reverse: bool = False) -> list[T]:
    """Sort `items` in place using Bubble Sort (front-placing pass) and return it.

    Time Complexity: O(n^2) worst/average, O(n) best (already sorted)
    Space Complexity: O(1)
    """
    n = len(items)
    if n <= 1:
        return items

    key_fn = key if key is not None else (lambda x: x)

    for i in range(n - 1):
        swapped = False
        for j in range(n - 1, i, -1):
            left_val = key_fn(items[j - 1])
            right_val = key_fn(items[j])
            should_swap = right_val > left_val if reverse else right_val < left_val
            if should_swap:
                items[j], items[j - 1] = items[j - 1], items[j]
                swapped = True
        if not swapped:
            break

    return items


if __name__ == "__main__":
    sample = [2, 1, 7, 4]
    print("Sorted:", bubble_sort(sample))
