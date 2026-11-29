# Smart Delivery Route Optimization System

A menu-driven Python program that models delivery locations as a graph,
finds shortest routes with Dijkstra's algorithm, schedules deliveries with
a greedy (earliest deadline first) approach, and visualizes the results.

## Data Structures Used
- Graph (adjacency list using dict): locations and roads
- Priority queue (heapq): Dijkstra and delivery scheduling
- Hashing (dict): fast location lookup
- List: delivery orders

## Requirements
- Python 3.10+
- `pip install matplotlib networkx`

## How to Run
```
python main.py
```
Choose option 6 to load sample data, then try the other options.

## Menu Options
1. Add location  2. Add road  3. Show graph  4. Shortest path
5. Schedule deliveries  6. Load sample data  7. Run benchmark
8. Visualize route  9. Plot benchmark graph  0. Exit

## Run Tests
```
python tests.py
```

## Complexity
| Operation | Time | Space |
|---|---|---|
| Dijkstra (heap) | O((V+E) log V) | O(V) |
| Dijkstra (array) | O(V^2) | O(V) |
| Greedy scheduling | O(n log n) + n Dijkstra calls | O(n) |

## Project Structure
main.py, graph.py, shortest_path.py, scheduler.py, visualizer.py,
benchmark.py, tests.py, screenshots/

## Author
Diya 