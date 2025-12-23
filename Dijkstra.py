import matplotlib.pyplot as plt
import time
import heapq

maze = [
    [0, 1, 0, 0, 0],
    [0, 0, 0, 1, 0],
    [1, 0, 0, 1, 0],
    [1, 1, 0, 0, 0],
    [0, 0, 0, 1, 0]
]

start = (0, 0)
goal = (4, 4)

rows, cols = 5, 5

start_time = time.time()

pq = []
heapq.heappush(pq, (0, start))

distance = {start: 0}
came_from = {}

nodes_visited = 0

while pq:
    current_dist, current = heapq.heappop(pq)
    nodes_visited += 1

    if current == goal:
        break

    x, y = current

    for dx, dy in [(0,1), (1,0), (0,-1), (-1,0)]:
        nx, ny = x + dx, y + dy
        neighbor = (nx, ny)

        if 0 <= nx < rows and 0 <= ny < cols and maze[nx][ny] == 0:
            new_dist = current_dist + 1

            if neighbor not in distance or new_dist < distance[neighbor]:
                distance[neighbor] = new_dist
                came_from[neighbor] = current
                heapq.heappush(pq, (new_dist, neighbor))

path = []
current = goal
while current in came_from or current == start:
    path.append(current)
    if current == start:
        break
    current = came_from[current]

path.reverse()

end_time = time.time()
execution_time = end_time - start_time

plt.imshow(maze, cmap="gray")

for x, y in path:
    plt.scatter(y, x, c='red')

plt.title("Dijkstra Algorithm Path Visualization")
plt.text(
    0, 5.2,
    f"Execution Time: {execution_time:.6f} seconds\nNodes Visited: {nodes_visited}",
    fontsize=10
)

plt.axis("off")
plt.show()
