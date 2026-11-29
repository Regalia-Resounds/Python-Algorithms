"""Selection Sort implementation with optional key function and Vehicle example."""

from dataclasses import dataclass
from typing import Callable, Optional, TypeVar

T = TypeVar("T")


@dataclass
class Vehicle:
    """Simple vehicle model used to demonstrate sorting custom objects."""

    model: str
    year: int

    def __str__(self) -> str:
        return f"{self.model}, {self.year}"


def selection_sort(items: list[T], key: Optional[Callable[[T], object]] = None) -> list[T]:
    """Sort `items` in place using Selection Sort and return it.

    Time Complexity: O(n^2)
    Space Complexity: O(1)
    """
    n = len(items)
    key_fn = key if key is not None else (lambda x: x)

    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if key_fn(items[j]) < key_fn(items[min_idx]):  # type: ignore[operator]
                min_idx = j
        if min_idx != i:
            items[i], items[min_idx] = items[min_idx], items[i]

    return items


if __name__ == "__main__":
    vehicles = [
        Vehicle("Corolla", 2014),
        Vehicle("Galant", 2001),
        Vehicle("Yaris", 2016),
        Vehicle("Montero", 2009),
    ]
    ordered_vehicles = selection_sort(vehicles, key=lambda v: v.year)
    print("\n".join(str(v) for v in ordered_vehicles))
