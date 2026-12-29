# CSA1706 – Artificial Intelligence Lab (BFS & DFS)

Graph traversal implementations using Breadth-First Search (BFS) and Depth-First Search (DFS) in Python IDLE, along with output screenshots.

## Pseudocode

### Breadth-First Search (BFS)
```text
ALGORITHM BFS(graph, start)
    create set visited = {start}
    create queue Q = [start]

    WHILE Q is not empty DO
        node <- dequeue_front(Q)
        PRINT node

        FOR each neighbor IN graph[node] DO
            IF neighbor NOT IN visited THEN
                add neighbor to visited
                enqueue_back(Q, neighbor)
            END IF
        END FOR
    END WHILE
END ALGORITHM
```

### Depth-First Search (DFS)
```text
ALGORITHM DFS(graph, node, visited)
    add node to visited
    PRINT node

    FOR each neighbor IN graph[node] DO
        IF neighbor NOT IN visited THEN
            CALL DFS(graph, neighbor, visited)
        END IF
    END FOR
END ALGORITHM
```

## Complexity
* **Time Complexity:** $O(V + E)$
* **Space Complexity:** $O(V)$ for the `visited` set plus the queue (BFS) or recursion stack (DFS)

## Repository Files
| Graph | BFS Code | BFS Output | DFS Code | DFS Output |
| :--- | :--- | :--- | :--- | :--- |
| Lab 1 (A–G sketch) | `Lab1b .py` | `Lab1b.png` | `Lab1d.py` | `Lab1d.png` |
| Lab 2 (Tree 1) | `Lab2b.py` | `Lab2b.png` | `Lab2d.py` | `Lab2d.png` |
| Lab 3 (Tree 2) | `Lab3b.py` | `Lab3b.png` | `Lab3d.py` | `Lab3d.png` |
| Lab 4 (Undirected w/ cycle) | `Lab4b.py` | `Lab4b.png` | `Lab4d.py` | `Lab4d.png` |
| Lab 5 (Directed graph) | `Lab5b.py` | `Lab5b.png` | `Lab5d.py` | `Lab5d.png` |
