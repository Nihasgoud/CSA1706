from collections import deque

g = {1: [2, 3], 2: [4, 5], 3: [], 4: [], 5: []}
vis, q = {1}, deque([1])
print("BFS:", end=" ")
while q:
    n = q.popleft()
    print(n, end=" ")
    for nxt in g[n]:
        if nxt not in vis:
            vis.add(nxt); q.append(nxt)
