"""Unit tests for all Python Algorithms modules."""

import unittest

from binary_search import binary_search, binary_search_recursive, lower_bound, upper_bound
from bubble_sort import bubble_sort
from dynamic_programming import coin_change_min, fibonacci, knapsack_01
from graph_algorithms import bfs, dfs, dijkstra, shortest_path_unweighted
from insertion_sort import insertion_sort, insertion_sort_recursive
from merge_sort import merge_sort
from quick_sort import quick_sort
from selection_sort import Vehicle, selection_sort


class TestSortingAlgorithms(unittest.TestCase):
    CASES = [
        [],
        [1],
        [2, 1],
        [2, 1, 7, 4],
        [5, 4, 3, 2, 1],
        [1, 2, 3, 4, 5],
        [3, -1, 4, -1, 5, 9, 2, 6, 5],
    ]

    def test_all_sorts(self):
        for case in self.CASES:
            expected = sorted(case)
            self.assertEqual(bubble_sort(case.copy()), expected)
            self.assertEqual(insertion_sort(case.copy()), expected)
            self.assertEqual(insertion_sort_recursive(case.copy()), expected)
            self.assertEqual(selection_sort(case.copy()), expected)
            self.assertEqual(merge_sort(case.copy()), expected)
            self.assertEqual(quick_sort(case.copy()), expected)

    def test_bubble_sort_reverse(self):
        self.assertEqual(bubble_sort([2, 1, 7, 4], reverse=True), [7, 4, 2, 1])

    def test_selection_sort_vehicles(self):
        vehicles = [
            Vehicle("Corolla", 2014),
            Vehicle("Galant", 2001),
            Vehicle("Yaris", 2016),
            Vehicle("Montero", 2009),
        ]
        ordered = selection_sort(vehicles, key=lambda v: v.year)
        self.assertEqual([v.year for v in ordered], [2001, 2009, 2014, 2016])


class TestSearchingAlgorithms(unittest.TestCase):
    def test_binary_search(self):
        data = [1, 3, 3, 5, 7, 9]
        self.assertEqual(binary_search(data, 5), 3)
        self.assertEqual(binary_search(data, 4), -1)
        self.assertEqual(binary_search([], 1), -1)
        self.assertEqual(binary_search_recursive(data, 9), 5)
        self.assertEqual(binary_search_recursive(data, 0), -1)
        self.assertEqual(lower_bound(data, 3), 1)
        self.assertEqual(upper_bound(data, 3), 3)


class TestGraphAlgorithms(unittest.TestCase):
    def test_bfs_dfs_shortest_path(self):
        graph = {
            "A": ["B", "C"],
            "B": ["A", "D", "E"],
            "C": ["A", "F"],
            "D": ["B"],
            "E": ["B", "F"],
            "F": ["C", "E"],
        }
        self.assertEqual(bfs(graph, "A"), ["A", "B", "C", "D", "E", "F"])
        self.assertEqual(dfs(graph, "A"), ["A", "B", "D", "E", "F", "C"])
        self.assertEqual(shortest_path_unweighted(graph, "A", "F"), ["A", "C", "F"])
        self.assertEqual(shortest_path_unweighted(graph, "A", "Z"), [])

    def test_dijkstra(self):
        weighted = {
            "A": [("B", 4), ("C", 1)],
            "B": [("D", 1)],
            "C": [("B", 2), ("D", 5)],
            "D": [],
        }
        self.assertEqual(dijkstra(weighted, "A"), {"A": 0.0, "C": 1.0, "B": 3.0, "D": 4.0})


class TestDynamicProgramming(unittest.TestCase):
    def test_fibonacci(self):
        self.assertEqual([fibonacci(i) for i in range(8)], [0, 1, 1, 2, 3, 5, 8, 13])

    def test_knapsack(self):
        self.assertEqual(knapsack_01([1, 3, 4, 5], [1, 4, 5, 7], 7), 9)

    def test_coin_change(self):
        self.assertEqual(coin_change_min([1, 2, 5], 11), 3)
        self.assertEqual(coin_change_min([2], 3), -1)
        self.assertEqual(coin_change_min([1, 2], 0), 0)


if __name__ == "__main__":
    unittest.main()
