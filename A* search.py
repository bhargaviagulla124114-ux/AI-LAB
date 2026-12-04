
import heapq

graph = {
    'A': [('B', 1), ('C', 3)],
    'B': [('D', 3), ('E', 1)],
    'C': [('F', 5)],
    'D': [('G', 2)],
    'E': [('G', 4)],
    'F': [('G', 2)],
    'G': []
}

h = {
    'A': 5, 'B': 4, 'C': 4,
    'D': 2, 'E': 3, 'F': 2, 'G': 0
}

def astar(start, goal):
    queue = [(h[start], 0, [start])]
    visited = set()

    while queue:
        f, cost, path = heapq.heappop(queue)
        node = path[-1]

        if node == goal:
            return path, cost

        if node not in visited:
            visited.add(node)

            for neighbor, weight in graph[node]:
                new_cost = cost + weight
                new_f = new_cost + h[neighbor]

                heapq.heappush(
                    queue,
                    (new_f, new_cost, path + [neighbor])
                )

print("A* Path:", astar('A', 'G'))
