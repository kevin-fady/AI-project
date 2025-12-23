import matplotlib.pyplot as plt
import time

maze = [
    [0, 1, 0, 0, 0],
    [0, 0, 0, 1, 0],
    [1, 0, 0, 1, 0],
    [1, 1, 0, 0, 0],
    [0, 0, 0, 1, 0]
]

start = (0, 0)
goal = (4, 4)

def heuristic(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

start_time = time.time()

current = start
path = [current]
nodes_visited = 1

while current != goal:
    x, y = current
    neighbors = []

    for dx, dy in [(0,1), (1,0), (0,-1), (-1,0)]:
        nx, ny = x + dx, y + dy
        if 0 <= nx < 5 and 0 <= ny < 5 and maze[nx][ny] == 0:
            neighbors.append((nx, ny))

    if not neighbors:
        break

    next_move = min(neighbors, key=lambda n: heuristic(n, goal))

    if heuristic(next_move, goal) >= heuristic(current, goal):
        break

    current = next_move
    path.append(current)
    nodes_visited += 1

end_time = time.time()
execution_time = end_time - start_time

plt.imshow(maze, cmap="gray")

for x, y in path:
    plt.scatter(y, x, c='red')
plt.title("Hill Climbing Path Visualization")
plt.text(
    0, 5.1,
    f"Execution Time: {execution_time:.6f} seconds\nNodes Visited: {nodes_visited}",
    fontsize=10
)

plt.axis("off")
plt.show()
