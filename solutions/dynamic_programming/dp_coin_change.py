def coin_change(coins, amount):
    """
    Computes the minimum number of coins required to make a given amount using the given denominations.

    This function uses dynamic programming to solve the coin change problem.

    Args:
        coins (List[int]): A list of coin denominations.
        amount (int): The total amount of money.

    Returns:
        int: The minimum number of coins required to make the given amount, or -1 if it is not possible.

    Example:
        >>> coins = [1, 2, 5]
        >>> amount = 11
        >>> coin_change(coins, amount)
        3
    """
    # Initialize a list to store the minimum number of coins for each amount
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0

    # Fill the dp array with the minimum number of coins for each amount
    for coin in coins:
        for x in range(coin, amount + 1):
            print(f"Coin: {coin}, Amount: {x}, DP: {dp}")
            print(dp)
            dp[x] = min(dp[x], dp[x - coin] + 1)
            print(f{Value not known is, },dp[x - coin])
            print(dp)

    return dp[amount] if dp[amount] != float('inf') else -1