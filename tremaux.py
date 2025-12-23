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

rows, cols = 5, 5

visited = [[0 for _ in range(cols)] for _ in range(rows)]

path = []
nodes_visited = 0

start_time = time.time()

def tremaux(current):
    global nodes_visited

    x, y = current
    path.append(current)
    visited[x][y] += 1
    nodes_visited += 1

    if current == goal:
        return True

    directions = [(0,1), (1,0), (0,-1), (-1,0)]

    for dx, dy in directions:
        nx, ny = x + dx, y + dy
        if (
            0 <= nx < rows and
            0 <= ny < cols and
            maze[nx][ny] == 0 and
            visited[nx][ny] == 0
        ):
            if tremaux((nx, ny)):
                return True

    path.pop()
    return False


tremaux(start)

end_time = time.time()
execution_time = end_time - start_time

plt.imshow(maze, cmap="gray")
for x, y in path:
    plt.scatter(y, x, c='red')

plt.title("Tremaux Algorithm Path Visualization")
plt.text(
    0, 5.2,
    f"Execution Time: {execution_time:.6f} seconds\nNodes Visited: {nodes_visited}",
    fontsize=10
)

plt.axis("off")
plt.show()
