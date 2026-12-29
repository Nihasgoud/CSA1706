g = {1: [2, 3], 2: [1, 5, 6], 3: [1, 4, 7], 4: [3, 8], 5: [2], 6: [2], 7: [3, 8], 8: [4, 7]}
vis = set()
def dfs(n):
    vis.add(n); print(n, end=" ")
    for nxt in g[n]:
        if nxt not in vis: dfs(nxt)
print("DFS:", end=" "); dfs(1)
