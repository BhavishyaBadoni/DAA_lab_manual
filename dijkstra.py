# dijkstra.py
# Dijkstra's Algorithm for shortest path from a source node
INF = 99999
graph = [
    [0, 4, 0, 0, 0, 0, 0, 8, 0],
    [4, 0, 8, 0, 0, 0, 0, 11, 0],
    [0, 8, 0, 7, 0, 4, 0, 0, 2],
    [0, 0, 7, 0, 9, 14, 0, 0, 0],
    [0, 0, 0, 9, 0, 10, 0, 0, 0],
    [0, 0, 4, 14, 10, 0, 2, 0, 0],
    [0, 0, 0, 0, 0, 2, 0, 1, 6],
    [8, 11, 0, 0, 0, 0, 1, 0, 7],
    [0, 0, 2, 0, 0, 0, 6, 7, 0]
]
source = 0
n = len(graph)

dist = [INF] * n
visited = [False] * n

dist[source] = 0

for _ in range(n):
    u = -1
    min_dist = INF
    for i in range(n):
        if not visited[i] and dist[i] < min_dist:
            min_dist = dist[i]
            u = i
    if u == -1:
        break
    visited[u] = True
    for v in range(n):
        if graph[u][v] > 0 and not visited[v] and dist[u] + graph[u][v] < dist[v]:
            dist[v] = dist[u] + graph[u][v]

print('Source node:', source)
for i in range(n):
    print('Distance to node', i, '=', dist[i])
