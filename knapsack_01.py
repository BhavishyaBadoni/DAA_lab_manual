# knapsack_01.py
# 0/1 Knapsack Problem using dynamic programming
values = [60, 100, 120]
weights = [10, 20, 30]
capacity = 50
n = len(values)

# Create DP table with zeros
dp = [[0 for _ in range(capacity + 1)] for _ in range(n + 1)]

for i in range(1, n + 1):
    for w in range(1, capacity + 1):
        if weights[i - 1] <= w:
            profit_with = values[i - 1] + dp[i - 1][w - weights[i - 1]]
            profit_without = dp[i - 1][w]
            if profit_with > profit_without:
                dp[i][w] = profit_with
            else:
                dp[i][w] = profit_without
        else:
            dp[i][w] = dp[i - 1][w]

print('Weights:', weights)
print('Values:', values)
print('Capacity:', capacity)
print('Maximum profit:', dp[n][capacity])
