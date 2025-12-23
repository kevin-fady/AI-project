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

def heuristic(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

start_time = time.time()

open_list = []
heapq.heappush(open_list, (0, start))

came_from = {}
g_cost = {start: 0}
nodes_visited = 0

while open_list:
    _, current = heapq.heappop(open_list)
    nodes_visited += 1

    if current == goal:
        break

    x, y = current

    for dx, dy in [(0,1), (1,0), (0,-1), (-1,0)]:
        nx, ny = x + dx, y + dy
        neighbor = (nx, ny)

        if 0 <= nx < rows and 0 <= ny < cols and maze[nx][ny] == 0:
            tentative_g = g_cost[current] + 1

            if neighbor not in g_cost or tentative_g < g_cost[neighbor]:
                came_from[neighbor] = current
                g_cost[neighbor] = tentative_g
                f_cost = tentative_g + heuristic(neighbor, goal)
                heapq.heappush(open_list, (f_cost, neighbor))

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

plt.title("A* Algorithm Path Visualization")
plt.text(
    0, 5.2,
    f"Execution Time: {execution_time:.6f} seconds\nNodes Visited: {nodes_visited}",
    fontsize=10
)

plt.axis("off")
plt.show()
