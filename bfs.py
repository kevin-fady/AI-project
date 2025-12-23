import matplotlib.pyplot as plt
import time
from collections import deque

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

queue = deque([start])
visited = set([start])
came_from = {}

nodes_visited = 0

while queue:
    current = queue.popleft()
    nodes_visited += 1

    if current == goal:
        break

    x, y = current

    for dx, dy in [(0,1), (1,0), (0,-1), (-1,0)]:
        nx, ny = x + dx, y + dy
        neighbor = (nx, ny)

        if (
            0 <= nx < rows and
            0 <= ny < cols and
            maze[nx][ny] == 0 and
            neighbor not in visited
        ):
            visited.add(neighbor)
            came_from[neighbor] = current
            queue.append(neighbor)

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

plt.title("Breadth-First Search Path Visualization")
plt.text(
    0, 5.2,
    f"Execution Time: {execution_time:.6f} seconds\nNodes Visited: {nodes_visited}",
    fontsize=10
)

plt.axis("off")
plt.show()
