g = {0: [1], 1: [3], 2: [1], 3: [2, 4], 4: [5], 5: [7], 6: [4], 7: [6]}
vis = set()
def dfs(n):
    vis.add(n); print(n, end=" ")
    for nxt in g[n]:
        if nxt not in vis: dfs(nxt)
print("DFS:", end=" "); dfs(0)
