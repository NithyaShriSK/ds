import heapq

def dijkstra(graph, start, end):
    pq = [(0, start)]
    
    dist = {node: float('inf') for node in graph}
    dist[start] = 0
    
    
    parent = {node: None for node in graph}

    while pq:
        current_dist, current_node = heapq.heappop(pq)

        for neighbor, weight in graph[current_node]:
            distance = current_dist + weight

            if distance < dist[neighbor]:
                dist[neighbor] = distance
                parent[neighbor] = current_node
                heapq.heappush(pq, (distance, neighbor))

    path = []
    node = end
    while node:
        path.append(node)
        node = parent[node]
    
    path.reverse()
    
    return dist[end], path

graph = {
    'A': [('B', 4), ('C', 2)],
    'B': [('C', 5), ('D', 10)],
    'C': [('D', 3)],
    'D': []
}

start = 'A'
end = 'D'

time, route = dijkstra(graph, start, end)

print("Shortest Time:", time)
print("Route:", route)