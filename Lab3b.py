from collections import deque

g = {1: [2, 7], 2: [3, 6], 3: [4, 5], 4: [], 5: [], 6: [], 7: [8, 10], 8: [9], 9: [], 10: []}
vis, q = {1}, deque([1])
print("BFS:", end=" ")
while q:
    n = q.popleft()
    print(n, end=" ")
    for nxt in g[n]:
        if nxt not in vis:
            vis.add(nxt); q.append(nxt)
