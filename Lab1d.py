from collections import deque

graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F', 'G'],
    'D': [], 'E': [], 'F': [], 'G': []
}
def dfs(n, visited=None):
    if visited is None:
        visited = set()
    visited.add(n)
    print(n, end=" ")
    for nxt in graph[n]:
        if nxt not in visited:
            dfs(nxt, visited)

print("DFS:", end=" "); dfs('A')
