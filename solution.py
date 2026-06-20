import sys
 
def main():
    data = sys.stdin.read().split()
    idx = 0
    N = int(data[idx]); idx += 1
    M = int(data[idx]); idx += 1
 
    grid = []
    for i in range(N):
        row = [int(data[idx + j]) for j in range(M)]
        idx += M
        grid.append(row)
 
    NEG = float('-inf')
 
    dp = [[NEG] * M for _ in range(M)]
    c1_0, c2_0 = 0, M - 1
    dp[c1_0][c2_0] = grid[0][c1_0] + (0 if c1_0 == c2_0 else grid[0][c2_0])
 
    for i in range(N - 1):
        ndp = [[NEG] * M for _ in range(M)]
        for c1 in range(M):
            for c2 in range(M):
                base = dp[c1][c2]
                if base == NEG:
                    continue
                for nc1 in range(max(0, c1 - 1), min(M - 1, c1 + 1) + 1):
                    for nc2 in range(max(0, c2 - 1), min(M - 1, c2 + 1) + 1):
                        collect = grid[i + 1][nc1] + (0 if nc1 == nc2 else grid[i + 1][nc2])
                        val = base + collect
                        if val > ndp[nc1][nc2]:
                            ndp[nc1][nc2] = val
        dp = ndp
 
    ans = max(max(row) for row in dp)
    print(ans)
 
if __name__ == "__main__":
    main()
