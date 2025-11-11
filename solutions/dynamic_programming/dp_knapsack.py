import numpy as np

def knapsack(W, wt, val, n):
    """
    Computes the maximum value that can be put in a knapsack of a given capacity.

    This function uses dynamic programming to solve the 0/1 knapsack problem.

    Args:
        W (int): The maximum capacity of the knapsack.
        wt (List[int]): A list of weights of the items.
        val (List[int]): A list of values of the items.
        n (int): The number of items.

    Returns:
        int: The maximum value that can be put in the knapsack.

    Example:
        >>> W = 50
        >>> wt = [10, 20, 30]
        >>> val = [60, 100, 120]
        >>> n = len(wt)
        >>> knapsack(W, wt, val, n)
        220
    """
    # Initialize a 2D array with 0s
    dp = [[0 for i in range(W+1)] for j in range(n+1)]
    # Fill the 2D array with the maximum value that can be obtained
    for i in range(1, n+1):
        for w in range(1, W+1):
            if wt[i-1] <= w:
                dp[i][w] = max(val[i-1] + dp[i-1][w-wt[i-1]], dp[i-1][w])
            else:
                dp[i][w] = dp[i-1][w]
    return dp[n][W]

def knapsack_np(W, wt, val, n):
    """
    Computes the maximum value that can be put in a knapsack of a given capacity.

    Args:
        W (int): The maximum capacity of the knapsack.
        wt (List[int]): A list of weights of the items.
        val (List[int]): A list of values of the items.
        n (int): The number of items.

    Returns:
        int: The maximum value that can be put in the knapsack.

    See Also:
        knapsack: The original function knapsack(W, wt, val, n), which solves the same without using numpy.
    """
    # Initialize a 2D numpy array with 0s
    dp = np.zeros((n+1, W+1), dtype=int)
    # Fill the 2D array with the maximum value that can be obtained
    for i in range(1, n+1):
        for w in range(1, W+1):
            if wt[i-1] <= w:
                dp[i][w] = max(val[i-1] + dp[i-1][w-wt[i-1]], dp[i-1][w])
            else:
                dp[i][w] = dp[i-1][w]
    return dp[n][W]

import numpy as np

def knapsack_np_ext(W, wt, val):
    """
    Computes the maximum value that can be put in a knapsack of a given capacity.

    Args:
        W (int): The maximum capacity of the knapsack.
        wt (List[int]): A list of weights of the items.
        val (List[int]): A list of values of the items.

    Returns:
        int: The maximum value that can be put in the knapsack.

    Raises:
        ValueError: If the lengths of wt and val are not equal.

    Example:
        >>> W = 50
        >>> wt = [10, 20, 30]
        >>> val = [60, 100, 120]
        >>> knapsack(W, wt, val)
        220
    """
    if len(wt) != len(val):
        raise ValueError("The lengths of wt and val must be equal")

    n = len(wt)  # Anzahl der Gegenstände ergibt sich aus der Länge der Liste wt
    # Initialize a 2D array with 0s using numpy
    dp = np.zeros((n+1, W+1), dtype=int)
    # Fill the 2D array with the maximum value that can be obtained
    for i in range(1, n+1):
        for w in range(1, W+1):
            if wt[i-1] <= w:
                dp[i][w] = max(val[i-1] + dp[i-1][w-wt[i-1]], dp[i-1][w])
            else:
                dp[i][w] = dp[i-1][w]
            print(f"dp[{i}][{w}] = {dp[i][w]}")
    return dp[n][W]