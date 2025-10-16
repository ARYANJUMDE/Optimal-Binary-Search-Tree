### Name: Aryan Vinod Jumde
### Roll no.: 08
### Class: A2 B1
### Optimal Binary Search Tree

def optimal_bst(p, q, n):
    e = [[0 for _ in range(n+2)] for _ in range(n+2)]
    w = [[0 for _ in range(n+2)] for _ in range(n+2)]
    root = [[0 for _ in range(n+1)] for _ in range(n+1)]

    # Initialization
    for i in range(1, n+2):
        e[i][i-1] = q[i-1]
        w[i][i-1] = q[i-1]

    # Main DP computation
    for l in range(1, n+1):
        for i in range(1, n-l+2):
            j = i + l - 1
            e[i][j] = float('inf')
            w[i][j] = w[i][j-1] + p[j-1] + q[j]
            for r in range(i, j+1):
                t = e[i][r-1] + e[r+1][j] + w[i][j]
                if t < e[i][j]:
                    e[i][j] = t
                    root[i][j] = r
    return e, root
n = 4
keys = [10, 20, 30, 40]
p = [0.1, 0.2, 0.4, 0.3]
q = [0.05, 0.1, 0.05, 0.05, 0.1]

e, root = optimal_bst(p, q, n)

print("Minimum Expected Search Cost:", round(e[1][n], 4))
print("\nRoot Matrix:")
for row in root[1:n+1]:
    print(row[1:n+1])
