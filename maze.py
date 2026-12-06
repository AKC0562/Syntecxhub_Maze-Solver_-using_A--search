# 2D list :

maze = [
    [0,0,0,1,0],
    [1,1,0,1,0],
    [0,0,0,0,0],
    [0,1,1,1,0],
    [0,0,0,0,0]
]

start = (0,0)
goal = (4,4)
# maze[4][4] = 1


# neighbor detection function

def get_neighbors(position,maze):
    row, col = position

    direction = [
        (0,1),    #for right direction
        (1,0),    #for downward direction
        (-1,0),   #for upward direction
        (0,-1),   #for left direction
    ]

    neighbours = []

    for dir_row, dir_col in direction:
        new_row = row + dir_row
        new_col = col + dir_col

    # checking the boundries
        if 0 <= new_row < len(maze) and 0 <= new_col<len(maze[0]):
            if maze[new_row][new_col] == 0 :
                neighbours.append((new_row,new_col))
    return neighbours