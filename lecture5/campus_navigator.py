import heapq

buildings = ["A", "B", "C", "D", "E", "F"]
roads = [
    (4, "A", "B"), (3, "A", "C"), (2, "B", "C"),
    (7, "B", "D"), (8, "C", "E"), (2, "D", "E"),
    (6, "E", "F"), (5, "D", "F"), (3, "C", "D"),
]


def build_graph(roads):
    graph = {}
    for cost, u, v in roads:
        graph.setdefault(u, []).append((v, cost))
        graph.setdefault(v, []).append((u, cost))
    return graph


def dijkstra(graph, start, target):
    dist = {node: float("inf") for node in graph}
    prev = {node: None for node in graph}
    dist[start] = 0
    heap = [(0, start)]

    while heap:
        d, node = heapq.heappop(heap)
        if d > dist[node]:
            continue
        if node == target:
            break
        for nxt, weight in graph[node]:
            new_dist = d + weight
            if new_dist < dist[nxt]:
                dist[nxt] = new_dist
                prev[nxt] = node
                heapq.heappush(heap, (new_dist, nxt))

    if dist[target] == float("inf"):
        return None, None

    path = []
    node = target
    while node is not None:
        path.append(node)
        node = prev[node]
    return path[::-1], dist[target]


if __name__ == "__main__":
    graph = build_graph(roads)
    print("=== Campus Navigator (Dijkstra) ===")
    start = input("Start building: ").strip().upper()
    target = input("Target building: ").strip().upper()

    if start not in graph or target not in graph:
        print("Unknown building. Choose from:", ", ".join(buildings))
    else:
        path, distance = dijkstra(graph, start, target)
        if path is None:
            print("No path between these buildings.")
        else:
            print("  Shortest path:", " -> ".join(path))
            print("  Distance:", distance)
