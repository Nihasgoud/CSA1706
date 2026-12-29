from collections import deque

g = {1: [2, 3], 2: [1, 5, 6], 3: [1, 4, 7], 4: [3, 8], 5: [2], 6: [2], 7: [3, 8], 8: [4, 7]}
vis, q = {1}, deque([1])
print("BFS:", end=" ")
while q:
    n = q.popleft()
    print(n, end=" ")
    for nxt in g[n]:
        if nxt not in vis:
            vis.add(nxt); q.append(nxt)
