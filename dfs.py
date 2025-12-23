import matplotlib.pyplot as plt
import time

maze = [
    [0, 1, 0, 0, 0],
    [0, 1, 0, 1, 0],
    [0, 0, 0, 1, 0],
    [1, 1, 0, 0, 0],
    [0, 0, 0, 1, 0]
]

start = (0, 0)
goal = (4, 4)

visited = set()
path = []
nodes_visited = 0

def dfs(position):
    global nodes_visited
    nodes_visited += 1

    if position == goal:
        path.append(position)
        return True

    if position in visited:
        return False

    visited.add(position)
    x, y = position

    if maze[x][y] == 1:
        return False

    directions = [(0,1),(1,0),(0,-1),(-1,0)]

    for dx, dy in directions:
        nx, ny = x + dx, y + dy
        if 0 <= nx < 5 and 0 <= ny < 5:
            if dfs((nx, ny)):
                path.append(position)
                return True

    return False

start_time = time.time()

dfs(start)

end_time = time.time()
execution_time = end_time - start_time

path.reverse()

print("DFS Path:", path)
print("Nodes Visited:", nodes_visited)
print("Execution Time:", execution_time)

plt.imshow(maze, cmap="gray")

for x, y in path:
    plt.scatter(y, x, c='red')

plt.title("DFS Path Visualization")
plt.text(
    0, 5.1,
    f"Execution Time: {execution_time:.6f} seconds\nNodes Visited: {nodes_visited}",
    fontsize=10
)

plt.axis("off")
plt.show()
