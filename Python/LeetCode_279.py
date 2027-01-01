def numSquares(n : int) -> int:
    squares = [ i ** 2 for i in range(101) ]

    dp = [ i for i in range(n + 1) ]

    for square in squares:
        new_dp = [ dp[i] for i in range(n + 1) ]
        for target in range(square, n + 1):
            new_dp[target] = min(dp[target], dp[target - square] + 1, new_dp[target - square] + 1)
        dp = new_dp

    return new_dp[n]
