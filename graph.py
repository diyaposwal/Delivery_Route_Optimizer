class Graph:
    def __init__(self):
        self.adj = {}  # {location: {neighbor: distance}}

    def add_location(self, name):
        if not name or not name.strip():
            raise ValueError("Location name cannot be empty")
        if name in self.adj:
            raise ValueError(f"'{name}' already exists")
        self.adj[name] = {}

    def add_road(self, u, v, distance):
        if u not in self.adj or v not in self.adj:
            raise ValueError("Please add both locations first")
        if distance <= 0:
            raise ValueError("Distance must be positive")
        self.adj[u][v] = distance
        self.adj[v][u] = distance  # two-way road

    def display(self):
        if not self.adj:
            print("Graph is empty")
        for loc, nbrs in self.adj.items():
            print(loc, "->", nbrs)