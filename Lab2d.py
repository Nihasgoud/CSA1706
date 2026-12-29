g = {1: [2, 3], 2: [4, 5], 3: [], 4: [], 5: []}
vis = set()
def dfs(n):
    vis.add(n); print(n, end=" ")
    for nxt in g[n]:
        if nxt not in vis: dfs(nxt)
print("DFS:", end=" "); dfs(1)
