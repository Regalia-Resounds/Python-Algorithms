"""Classic Dynamic Programming algorithms (Fibonacci, 0/1 Knapsack, Coin Change)."""


def fibonacci(n: int) -> int:
    """Return the n-th Fibonacci number (0-indexed) using O(1) space tabulation."""
    if n < 0:
        raise ValueError("n must be non-negative")
    if n <= 1:
        return n
    prev, curr = 0, 1
    for _ in range(2, n + 1):
        prev, curr = curr, prev + curr
    return curr


def knapsack_01(weights: list[int], values: list[int], capacity: int) -> int:
    """Return maximum value achievable within `capacity` for 0/1 Knapsack.

    Time Complexity: O(n * capacity)
    Space Complexity: O(capacity)
    """
    if len(weights) != len(values):
        raise ValueError("weights and values must have the same length")
    if capacity < 0:
        raise ValueError("capacity must be non-negative")

    dp = [0] * (capacity + 1)
    for w, v in zip(weights, values):
        if w < 0:
            raise ValueError("weights must be non-negative")
        for c in range(capacity, w - 1, -1):
            dp[c] = max(dp[c], dp[c - w] + v)
    return dp[capacity]


def coin_change_min(coins: list[int], amount: int) -> int:
    """Return minimum number of coins to make `amount`, or -1 if impossible.

    Time Complexity: O(len(coins) * amount)
    Space Complexity: O(amount)
    """
    if amount < 0:
        return -1
    if amount == 0:
        return 0

    inf = amount + 1
    dp = [inf] * (amount + 1)
    dp[0] = 0

    for coin in coins:
        if coin <= 0:
            continue
        for x in range(coin, amount + 1):
            if dp[x - coin] + 1 < dp[x]:
                dp[x] = dp[x - coin] + 1

    return -1 if dp[amount] == inf else dp[amount]


if __name__ == "__main__":
    print("fib(10):", fibonacci(10))
    print("knapsack:", knapsack_01([1, 3, 4, 5], [1, 4, 5, 7], 7))
    print("coin_change(11):", coin_change_min([1, 2, 5], 11))
