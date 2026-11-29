from graph import Graph
from shortest_path import dijkstra, dijkstra_array
from scheduler import schedule_deliveries
from benchmark import build_graph

passed = 0
total = 0

def check(name, condition):
    global passed, total
    total += 1
    if condition:
        passed += 1
        print("PASS:", name)
    else:
        print("FAIL:", name)

def expect_error(name, func):
    global passed, total
    total += 1
    try:
        func()
        print("FAIL:", name, "(no error raised)")
    except ValueError:
        passed += 1
        print("PASS:", name)

def sample_graph():
    g = Graph()
    for n in ["Depot", "A", "B", "C", "D"]:
        g.add_location(n)
    g.add_road("Depot", "A", 4)
    g.add_road("A", "B", 3)
    g.add_road("Depot", "C", 10)
    g.add_road("B", "C", 2)
    return g

g = sample_graph()

print("\n--- VALID CASES ---")
check("Shortest path Depot -> B", dijkstra(g, "Depot", "B") == (7, ["Depot", "A", "B"]))
check("Shortest path Depot -> C", dijkstra(g, "Depot", "C") == (9, ["Depot", "A", "B", "C"]))
rg = build_graph(200)
check("Heap and array Dijkstra give same distance",
      dijkstra(rg, "0", "199")[0] == dijkstra_array(rg, "0", "199"))

print("\n--- INVALID CASES ---")
expect_error("Empty location name", lambda: Graph().add_location(""))
expect_error("Spaces-only location name", lambda: Graph().add_location("   "))
expect_error("Duplicate location", lambda: sample_graph().add_location("A"))
expect_error("Negative distance", lambda: sample_graph().add_road("A", "B", -5))
expect_error("Zero distance", lambda: sample_graph().add_road("A", "B", 0))
expect_error("Road to non-existent location", lambda: sample_graph().add_road("A", "Z", 5))
expect_error("Shortest path with unknown source", lambda: dijkstra(g, "Z", "A"))

print("\n--- BOUNDARY CASES ---")
single = Graph()
single.add_location("X")
check("Single node graph, source = destination", dijkstra(single, "X", "X") == (0, ["X"]))
check("Source = destination in normal graph", dijkstra(g, "A", "A") == (0, ["A"]))
expect_error("Empty graph path search", lambda: dijkstra(Graph(), "A", "B"))

print("\n--- DISCONNECTED GRAPH ---")
check("Unreachable node returns no path", dijkstra(g, "Depot", "D") == (None, []))
plan = schedule_deliveries(g, "Depot", [("D", 10)])
check("Scheduler marks unreachable delivery", plan[0][1] == "UNREACHABLE")

print("\n--- SCHEDULER ---")
plan = schedule_deliveries(g, "Depot", [("B", 10), ("C", 12)])
check("Deliveries on time", plan[0][3] == "ON TIME" and plan[1][3] == "ON TIME")
plan = schedule_deliveries(g, "Depot", [("C", 5)])
check("Late delivery detected", plan[0][3] == "LATE")
check("No orders gives empty plan", schedule_deliveries(g, "Depot", []) == [])
expect_error("Invalid depot", lambda: schedule_deliveries(g, "Nowhere", [("A", 5)]))

print("\n--- VARYING GRAPH SIZES ---")
for size in (10, 100, 1000):
    big = build_graph(size)
    d, path = dijkstra(big, "0", str(size - 1))
    check(f"Graph with {size} nodes", d is not None and path[0] == "0")

print(f"\nResult: {passed}/{total} tests passed")a