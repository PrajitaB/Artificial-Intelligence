"""Problem Statement: Given a grid-based maze where 0 represents walls and 1 represents walkable paths, find the shortest path from a start cell to an end cell.

Tasks:
Use BFS to find the shortest path.
Use DFS to explore all possible paths and report one valid path (not necessarily the shortest).
Compare the number of nodes explored by BFS and DFS."""


from collections import deque

# MAZE Input (Manually)
def get_maze_input():
    rows = int(input("Enter number of rows: "))
    cols = int(input("Enter number of columns: "))
    
    print("Enter maze row by row (use 0 for walls, 1 for paths, separate numbers by spaces):")
    maze = []
    for i in range(rows):
        while True:
            try:
                row = list(map(int, input(f"Row {i + 1}: ").split()))
                if len(row) == cols and all(x in [0, 1] for x in row):
                    maze.append(row)
                    break
                print(f"Please enter exactly {cols} numbers (0 or 1)")
            except ValueError:
                print("Invalid input. Please enter numbers separated by spaces")
    return maze

def get_start_end_positions(maze):
    rows, cols = len(maze), len(maze[0])
    
    while True:
        try:
            start_row = int(input("Enter start row (0-based): "))
            start_col = int(input("Enter start column (0-based): "))
            if 0 <= start_row < rows and 0 <= start_col < cols and maze[start_row][start_col] == 1:
                break
            print("Invalid start position. Must be on a path (1)")
        except ValueError:
            print("Please enter valid numbers")
    
    while True:
        try:
            end_row = int(input("Enter end row (0-based): "))
            end_col = int(input("Enter end column (0-based): "))
            if 0 <= end_row < rows and 0 <= end_col < cols and maze[end_row][end_col] == 1:
                break
            print("Invalid end position. Must be on a path (1)")
        except ValueError:
            print("Please enter valid numbers")
    
    return (start_row, start_col), (end_row, end_col)

# BFS to find shortest path
def bfs(maze, start, end):
    rows, cols = len(maze), len(maze[0])
    queue = deque([(start, [start])])
    visited = {start}
    nodes_explored = 0
    
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    
    while queue:
        (current_row, current_col), path = queue.popleft()
        nodes_explored += 1
        
        if (current_row, current_col) == end:
            return path, nodes_explored
        
        for dx, dy in directions:
            next_row, next_col = current_row + dx, current_col + dy
            
            if (0 <= next_row < rows and 
                0 <= next_col < cols and 
                maze[next_row][next_col] == 1 and 
                (next_row, next_col) not in visited):
                
                visited.add((next_row, next_col))
                queue.append(((next_row, next_col), path + [(next_row, next_col)]))
    
    return None, nodes_explored

# DFS to explore all possible paths
def dfs(maze, start, end):
    rows, cols = len(maze), len(maze[0])
    stack = [(start, [start])]
    visited = {start}
    nodes_explored = 0
    
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    
    while stack:
        (current_row, current_col), path = stack.pop()
        nodes_explored += 1
        
        if (current_row, current_col) == end:
            return path, nodes_explored
        
        for dx, dy in directions:
            next_row, next_col = current_row + dx, current_col + dy
            
            if (0 <= next_row < rows and 
                0 <= next_col < cols and 
                maze[next_row][next_col] == 1 and 
                (next_row, next_col) not in visited):
                
                visited.add((next_row, next_col))
                stack.append(((next_row, next_col), path + [(next_row, next_col)]))
    
    return None, nodes_explored

# Print MAZE with path
def print_maze_with_path(maze, path):
    display_maze = [row[:] for row in maze]
    
    for row, col in path:
        display_maze[row][col] = '*'
    
    for row in display_maze:
        for cell in row:
            if cell == '*':
                print('*', end=' ')
            else:
                print(cell, end=' ')
        print()

def main():
    maze = get_maze_input() #Inputs
    start, end = get_start_end_positions(maze) #Inputs
    
    # Result with BFS
    print("\nSolving using BFS:")
    bfs_path, bfs_nodes = bfs(maze, start, end)
    
    if bfs_path:
        print("\nBFS Path found!")
        print("BFS Path length:", len(bfs_path))
        print("\nMaze with BFS path:")
        print_maze_with_path(maze, bfs_path)
    else:
        print("No path found using BFS")
    
    # Result with DFS
    print("\nSolving using DFS:")
    dfs_path, dfs_nodes = dfs(maze, start, end)
    
    if dfs_path:
        print("\nDFS Path found!")
        print("DFS Path length:", len(dfs_path))
        print("\nMaze with DFS path:")
        print_maze_with_path(maze, dfs_path)
    else:
        print("No path found using DFS")
    
    # Comparision of the number of nodes explored by BFS and DFS
    if bfs_path and dfs_path:
        print("\nComparison:")
        print(f"BFS: Nodes explored- {bfs_nodes}")
        print(f"DFS: Nodes explored- {dfs_nodes}")

if __name__ == "__main__":
    main()