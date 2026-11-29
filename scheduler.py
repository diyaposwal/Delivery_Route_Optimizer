import heapq
from shortest_path import dijkstra

def schedule_deliveries(graph, depot, orders):
    """orders = [(location, deadline), ...]"""
    if depot not in graph.adj:
        raise ValueError("Depot does not exist")
    heap = [(deadline, loc) for loc, deadline in orders]
    heapq.heapify(heap)
    current, total, plan = depot, 0, []
    while heap:
        deadline, loc = heapq.heappop(heap)
        d, path = dijkstra(graph, current, loc)
        if d is None:
            plan.append((loc, "UNREACHABLE", deadline))
            continue
        total += d
        status = "ON TIME" if total <= deadline else "LATE"
        plan.append((loc, total, deadline, status, path))
        current = loc
    return plan