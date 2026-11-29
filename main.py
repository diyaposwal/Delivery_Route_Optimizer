from graph import Graph
from shortest_path import dijkstra
from scheduler import schedule_deliveries
from benchmark import run_benchmark
from visualizer import draw_route,plot_benchmark

g = Graph()

def load_sample():
    for n in ["Depot", "A", "B", "C", "D"]:
        if n not in g.adj:
            g.add_location(n)
    g.add_road("Depot", "A", 4)
    g.add_road("A", "B", 3)
    g.add_road("Depot", "C", 10)
    g.add_road("B", "C", 2)
    print("Sample data loaded (D is isolated, so it is disconnected).")

def menu():
    print("\n===== Delivery Route Optimizer =====")
    print("1. Add location")
    print("2. Add road")
    print("3. Show graph")
    print("4. Shortest path")
    print("5. Schedule deliveries")
    print("6. Load sample data")
    print("7.Run benchmark")
    print("8.Visualize route")
    print("9.Plot benchmark graph")
    print("0. Exit")

while True:
    menu()
    choice = input("Choice: ").strip()
    try:
        if choice == "1":
            g.add_location(input("Location name: ").strip())
            print("Location added.")
        elif choice == "2":
            u = input("From: ").strip()
            v = input("To: ").strip()
            g.add_road(u, v, float(input("Distance: ")))
            print("Road added.")
        elif choice == "3":
            g.display()
        elif choice == "4":
            s = input("Source: ").strip()
            d = input("Destination: ").strip()
            dist, path = dijkstra(g, s, d)
            if dist is None:
                print("No path found")
            else:
                print("Distance:", dist, "| Path:", " -> ".join(path))
        elif choice == "5":
            depot = input("Depot: ").strip()
            orders = []
            n = int(input("Number of deliveries: "))
            for i in range(n):
                loc = input(f"Delivery {i+1} location: ").strip()
                dl = float(input("Deadline: "))
                orders.append((loc, dl))
            for step in schedule_deliveries(g, depot, orders):
                print(step)
        elif choice == "6":
            load_sample()
        elif choice=="7":
            run_benchmark()
        elif choice == "8":
            s = input("Source: ").strip()
            d = input("Destination: ").strip()
            dist, path = dijkstra(g, s, d)
            if dist is None:
                print("No path found")
            else:
                print("Distance:", dist, "| Path:", " -> ".join(path))
                draw_route(g, path)
        elif choice == "9":
            plot_benchmark(run_benchmark())
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, please select between 0 and 9.")
    except ValueError as e:
        print("Error:", e)