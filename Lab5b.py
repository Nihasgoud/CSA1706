from collections import deque

g = {0: [1], 1: [3], 2: [1], 3: [2, 4], 4: [5], 5: [7], 6: [4], 7: [6]}
vis, q = {0}, deque([0])
print("BFS:", end=" ")
while q:
    n = q.popleft()
    print(n, end=" ")
    for nxt in g[n]:
        if nxt not in vis:
            vis.add(nxt); q.append(nxt)
