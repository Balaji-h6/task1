import heapq
import math
def manhattan(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def euclidean(a, b):
    return math.sqrt((a[0] - b[0])**2 + (a[1] - b[1])**2)
def astar(maze, start, goal, heuristic_type="manhattan"):
    
    rows = len(maze)
    cols = len(maze[0])
    
    if heuristic_type == "euclidean":
        heuristic = euclidean
    else:
        heuristic = manhattan
    
    open_list = []
    heapq.heappush(open_list, (0, start))
    
    came_from = {}
    g_score = {start: 0}
    
    visited = set()
    
    while open_list:
        current_f, current = heapq.heappop(open_list)
        
        if current in visited:
            continue
        
        visited.add(current)
        
        if current == goal:
            return reconstruct_path(came_from, current)
        
        x, y = current
        
        neighbors = [(x+1,y), (x-1,y), (x,y+1), (x,y-1)]
        
        for nx, ny in neighbors:
            if 0 <= nx < rows and 0 <= ny < cols:
                if maze[nx][ny] == 1:
                    continue  
                tentative_g = g_score[current] + 1
                
                if (nx, ny) not in g_score or tentative_g < g_score[(nx, ny)]:
                    g_score[(nx, ny)] = tentative_g
                    f_score = tentative_g + heuristic((nx, ny), goal)
                    
                    heapq.heappush(open_list, (f_score, (nx, ny)))
                    came_from[(nx, ny)] = current
    
    
    return None


def reconstruct_path(came_from, current):
    path = [current]
    while current in came_from:
        current = came_from[current]
        path.append(current)
    path.reverse()
    return path



def print_maze(maze, path=None, start=None, goal=None):
    maze_copy = [row[:] for row in maze]
    
    if path:
        for x, y in path:
            maze_copy[x][y] = "*"
    
    if start:
        maze_copy[start[0]][start[1]] = "S"
    if goal:
        maze_copy[goal[0]][goal[1]] = "G"
    
    for row in maze_copy:
        print(" ".join(str(cell) for cell in row))
    print()


if __name__ == "__main__":
    
    maze = [
        [0,0,1,0,0],
        [0,0,1,0,1],
        [0,0,0,0,0],
        [1,1,1,1,0],
        [0,0,0,0,0]
    ]
    
    start = (0,0)
    goal = (4,3)
    
    path = astar(maze, start, goal, heuristic_type="manhattan")
    
    if path:
        print("✅ Shortest Path Found:")
        print(path)
        print("\nMaze with Path:")
        print_maze(maze, path, start, goal)
    else:
        print("❌ Goal is unreachable!")
