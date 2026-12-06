# formula for heuristic function : h(n) = |x1 - x2| + |y1 - y2|

#func for the same 

def m_dist(current, goal):
    row1,col1 = current
    row2,col2 = goal

    return abs(row1 - row2) + abs(col1 - col2)
