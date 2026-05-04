# lcs.py
# Longest Common Subsequence using dynamic programming
X = 'AGGTAB'
Y = 'GXTXAYB'
print('String 1:', X)
print('String 2:', Y)

m = len(X)
n = len(Y)
L = [[0 for _ in range(n + 1)] for _ in range(m + 1)]

for i in range(m):
    for j in range(n):
        if X[i] == Y[j]:
            L[i + 1][j + 1] = L[i][j] + 1
        else:
            if L[i][j + 1] >= L[i + 1][j]:
                L[i + 1][j + 1] = L[i][j + 1]
            else:
                L[i + 1][j + 1] = L[i + 1][j]

# Reconstruct LCS string
length = L[m][n]
index = length
lcs = [''] * index

i = m
j = n
while i > 0 and j > 0:
    if X[i - 1] == Y[j - 1]:
        lcs[index - 1] = X[i - 1]
        i -= 1
        j -= 1
        index -= 1
    elif L[i - 1][j] > L[i][j - 1]:
        i -= 1
    else:
        j -= 1

print('Longest Common Subsequence:', ''.join(lcs))
print('Length of LCS:', length)
