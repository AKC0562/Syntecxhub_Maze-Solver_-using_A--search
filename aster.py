# A* engine

import heapq
from maze import get_neighbors
from heuristic import m_dist


# main func

def aster(maze,start,goal):

    # Priorty queue or list
    open_list = []

    #Track for previous nodes
    came_from = {}

    #Actual cost from start 
    g_score = {start:0}

    #Estimated total cost 
    f_score = {
        start: m_dist(start,goal)
    }

    # Starting point node
    heapq.heappush(open_list,(f_score[start],start))

    while open_list:
        current_f, current = heapq.heappop(open_list)

        if current == goal:
            return reconstruct_path(came_from, current)

        for neighbour in get_neighbors(current, maze):
            tentative_g = g_score[current] + 1

            if tentative_g < g_score.get(neighbour, float("inf")):
                came_from[neighbour] = current
                g_score[neighbour] = tentative_g
                f_score[neighbour] = tentative_g + m_dist(neighbour, goal)
                heapq.heappush(open_list, (f_score[neighbour], neighbour))

    return None

def reconstruct_path(came_from, current):
    path = [current]

    while current in came_from:
        current = came_from[current]

        path.append(current)

    path.reverse()
    return path