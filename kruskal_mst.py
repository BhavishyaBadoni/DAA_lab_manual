# kruskal_mst.py
# Kruskal's Algorithm for Minimum Spanning Tree
vertices = 4
edges = [
    (0, 1, 10),
    (0, 2, 6),
    (0, 3, 5),
    (1, 3, 15),
    (2, 3, 4)
]

# Sort edges by weight using simple loops
def sort_edges(edges):
    for i in range(len(edges)):
        for j in range(i + 1, len(edges)):
            if edges[j][2] < edges[i][2]:
                edges[i], edges[j] = edges[j], edges[i]

sort_edges(edges)

parent = [i for i in range(vertices)]
rank = [0] * vertices

# Find set of element i

def find(parent, i):
    while parent[i] != i:
        i = parent[i]
    return i

# Union two sets x and y

def union(parent, rank, x, y):
    xroot = find(parent, x)
    yroot = find(parent, y)
    if rank[xroot] < rank[yroot]:
        parent[xroot] = yroot
    elif rank[xroot] > rank[yroot]:
        parent[yroot] = xroot
    else:
        parent[yroot] = xroot
        rank[xroot] += 1

mst = []
print('Edges sorted by weight:')
for edge in edges:
    print(edge)

for u, v, w in edges:
    x = find(parent, u)
    y = find(parent, v)
    if x != y:
        mst.append((u, v, w))
        union(parent, rank, x, y)

print('Minimum Spanning Tree edges:')
total_cost = 0
for u, v, w in mst:
    print(u, '-', v, 'weight =', w)
    total_cost += w
print('Total cost of MST:', total_cost)
