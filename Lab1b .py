from collections import deque

graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F', 'G'],
    'D': [], 'E': [], 'F': [], 'G': []
}

def bfs(start):
    visited, q = {start}, deque([start])
    while q:
        n = q.popleft()
        print(n, end=" ")
        for nxt in graph[n]:
            if nxt not in visited:
                visited.add(nxt)
                q.append(nxt)

print("BFS:", end=" "); bfs('A')
