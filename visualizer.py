import os
import matplotlib.pyplot as plt
import networkx as nx

def draw_route(graph, path=None, save_as="screenshots/route.png"):
    if not graph.adj:
        raise ValueError("Graph is empty")
    G = nx.Graph()
    for u, nbrs in graph.adj.items():
        G.add_node(u)
        for v, w in nbrs.items():
            G.add_edge(u, v, weight=w)

    pos = nx.spring_layout(G, seed=42)
    plt.figure(figsize=(8, 6))
    nx.draw_networkx_nodes(G, pos, node_color="lightblue", node_size=900)
    nx.draw_networkx_edges(G, pos, edge_color="gray")
    if path and len(path) > 1:
        route_edges = list(zip(path, path[1:]))
        nx.draw_networkx_edges(G, pos, edgelist=route_edges, edge_color="red", width=3)
        nx.draw_networkx_nodes(G, pos, nodelist=path, node_color="orange", node_size=900)
    nx.draw_networkx_labels(G, pos)
    nx.draw_networkx_edge_labels(G, pos, edge_labels=nx.get_edge_attributes(G, "weight"))
    plt.title("Delivery Route (red = optimized path)")
    plt.axis("off")

    os.makedirs("screenshots", exist_ok=True)
    plt.savefig(save_as)
    plt.show()

def plot_benchmark(results, save_as="screenshots/benchmark.png"):
    sizes = [r[0] for r in results]
    heap = [r[1] for r in results]
    arr = [r[2] for r in results]
    plt.figure(figsize=(8, 5))
    plt.plot(sizes, heap, marker="o", label="Heap Dijkstra")
    plt.plot(sizes, arr, marker="o", label="Array Dijkstra")
    plt.xlabel("Number of nodes")
    plt.ylabel("Runtime (seconds)")
    plt.title("Dijkstra Runtime vs Graph Size")
    plt.legend()
    plt.grid(True)

    os.makedirs("screenshots", exist_ok=True)
    plt.savefig(save_as)
    plt.show()
