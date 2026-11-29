# Python Algorithms

A clean, tested collection of classic sorting, searching, graph, and dynamic programming algorithms in Python.

## Modules

| Category | File | Algorithms | Time Complexity |
| --- | --- | --- | --- |
| Sorting | `bubble_sort.py` | Bubble Sort (front-placing, early exit) | $O(n^2)$ worst, $O(n)$ best |
| Sorting | `insertion_sort.py` | Insertion Sort (iterative & recursive) | $O(n^2)$ worst, $O(n)$ best |
| Sorting | `selection_sort.py` | Selection Sort (`key=` support + `Vehicle` demo) | $O(n^2)$ |
| Sorting | `merge_sort.py` | Merge Sort (stable) | $O(n \log n)$ |
| Sorting | `quick_sort.py` | Quick Sort (median-of-three) | $O(n \log n)$ avg |
| Searching | `binary_search.py` | Iterative, Recursive, `lower_bound`, `upper_bound` | $O(\log n)$ |
| Graphs | `graph_algorithms.py` | BFS, DFS, Unweighted Shortest Path, Dijkstra | $O(V + E)$ / $O((V + E) \log V)$ |
| Dynamic Programming | `dynamic_programming.py` | Fibonacci, 0/1 Knapsack, Coin Change | Problem-dependent |

## Running Tests

From the `Python Algorithms` directory:

```bash
python -m unittest test_algorithms.py -v
```
