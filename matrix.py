def matrix_chain_order(arr):
    n = len(arr)
    dp = [[0]*n for _ in range(n)]
    
    for L in range(2, n):  # chain length
        for i in range(1, n-L+1):
            j = i+L-1
            dp[i][j] = float('inf')
            for k in range(i, j):
                cost = dp[i][k] + dp[k+1][j] + arr[i-1]*arr[k]*arr[j]
                dp[i][j] = min(dp[i][j], cost)
    return dp[1][n-1]

arr = [10, 20, 30, 40]
print(matrix_chain_order(arr))