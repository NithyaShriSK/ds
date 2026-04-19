def find(parent, node):
    if parent[node] != node:
        parent[node] = find(parent, parent[node])
    return parent[node]


def union(parent, rank, u, v):
    root_u = find(parent, u)
    root_v = find(parent, v)

    if root_u != root_v:
        if rank[root_u] < rank[root_v]:
            parent[root_u] = root_v
        elif rank[root_u] > rank[root_v]:
            parent[root_v] = root_u
        else:
            parent[root_v] = root_u
            rank[root_u] += 1


def kruskal(vertices, edges):
    edges.sort(key=lambda x: x[2])
    
    parent = {}
    rank = {}
    
    for v in vertices:
        parent[v] = v
        rank[v] = 0

    mst = []
    total_cost = 0

    for u, v, weight in edges:
        if find(parent, u) != find(parent, v):
            union(parent, rank, u, v)
            mst.append((u, v, weight))
            total_cost += weight

    return mst, total_cost

vertices = ['A', 'B', 'C', 'D']

edges = [
    ('A', 'B', 2),
    ('A', 'C', 1),
    ('B', 'C', 3),
    ('B', 'D', 4),
    ('C', 'D', 5)
]

mst, cost = kruskal(vertices, edges)

print("Optimal Connections:", mst)
print("Minimum Cost:", cost)