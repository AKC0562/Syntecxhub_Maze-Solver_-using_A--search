from maze import maze, start, goal, get_neighbors
from heuristic import m_dist
from aster import aster

# for row in maze:
#     print(row)

# print(f"Start: {start}")
# print(f"Goal: {goal}")
# print(get_neighbors((2,2),maze))

# print(m_dist((2,2),(4,4)))

path = aster(maze,start,goal)

# print("Path:", path)

if path:
    display = [row.copy() for row in maze]
    for row, col in path :
        if(row,col)!=start and (row, col)!=goal:
            display[row][col] = "*"
    display[start[0]][start[1]] = "S"
    display[goal[0]][goal[1]] = "G"

    print("\n Maze solved.")

    for row in display:
        print("".join(map(str,row)))
else:
    print("No path found!")