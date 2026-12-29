g = {1: [2, 7], 2: [3, 6], 3: [4, 5], 4: [], 5: [], 6: [], 7: [8, 10], 8: [9], 9: [], 10: []}
vis = set()
def dfs(n):
    vis.add(n); print(n, end=" ")
    for nxt in g[n]:
        if nxt not in vis: dfs(nxt)
print("DFS:", end=" "); dfs(1)
