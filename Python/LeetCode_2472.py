# Reduction to maximum nonoverlapping intervals
def maxPalindromes(s: str, k: int) -> int:
    if k == 1:
        return len(s)

    n = len(s)
    dp = [ [ False for _ in range(n + 1) ] for _ in range(n + 1) ]

    for i in range(n + 1):
        dp[i][i] = True
    for i in range(n):
        dp[i][i + 1] = True

    candidates = []
    for length in range(2, n + 1):
        for i in range(0, n - length + 1):
            dp[i][i + length] = dp[i + 1][i + length - 1] and s[i] == s[i + length - 1]

            if k <= length and dp[i][i + length]:
                candidates.append((i, i + length))

    candidates.sort(key = lambda p : p[0])
    candidates.sort(key = lambda p : p[1])

    result = 0

    tail = 0
    for (i, j) in candidates:
        if tail <= i:
            result += 1
            tail = j

    return result
