import time
import random
from graph import Graph
from shortest_path import dijkstra, dijkstra_array

def build_graph(n):
    g = Graph()
    for i in range(n):
        g.add_location(str(i))
    for i in range(1, n):  # keeps graph connected
        g.add_road(str(i), str(random.randint(0, i - 1)), random.randint(1, 20))
    for _ in range(n * 2):  # extra random roads
        a, b = random.randint(0, n - 1), random.randint(0, n - 1)
        if a != b:
            g.add_road(str(a), str(b), random.randint(1, 20))
    return g

def run_benchmark(sizes=(10, 100, 500, 1000)):
    results = []
    print(f"{'Nodes':>6} | {'Heap (sec)':>12} | {'Array (sec)':>12}")
    print("-" * 36)
    for n in sizes:
        g = build_graph(n)
        t = time.perf_counter()
        dijkstra(g, "0", str(n - 1))
        t_heap = time.perf_counter() - t

        t = time.perf_counter()
        dijkstra_array(g, "0", str(n - 1))
        t_arr = time.perf_counter() - t

        print(f"{n:>6} | {t_heap:>12.6f} | {t_arr:>12.6f}")
        results.append((n, t_heap, t_arr))
    return results