# Maze Solver using A* Search 

## Description 
A Python-based maze solver that uses the A* search algorithm to find the shortest path from the search position to a goal. 

## Technologies:
- Python 3
- heapq
- A* Search Algorithm
- Manthattan Distance Heuristic

## Features:
- Maze representation using 2D lists
- Wall and boundary detection
- Shortest path calculation
- Path reconstruction
- No-path detection

## How to Run:

```bash
python main.py
```

## Algorithm

A* uses the followig formula:

  ### f(n) = g(n) + h(n)

- g(n): Actual movement cost
- h(n): Estimated distance to goal
- f(n): Total estimated cost 