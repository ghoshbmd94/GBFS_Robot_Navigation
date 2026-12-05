# GBFS Robot Navigation

A Python implementation of the Greedy Best-First Search (GBFS) algorithm for navigating a robot through a grid-based environment.

## Problem Statement

A robot is placed in a grid-based environment. It must navigate from a given starting position to a destination while avoiding obstacles. This project implements a problem-solving agent using Greedy Best-First Search (GBFS) to find a path from the start position to the goal position.

The agent uses the Manhattan distance heuristic to select the next position.

### Heuristic Function

```text
h(n) = |x_n - x_g| + |y_n - y_g|
```

The heuristic is the sum of the horizontal and vertical distances from the current position `(x_n, y_n)` to the goal `(x_g, y_g)`.

## Sample Input

| Input | Test Case 1 | Test Case 2 |
| --- | --- | --- |
| Grid size | 4 x 4 | 5 x 5 |
| Start | (0,0) | (0,0) |
| Goal | (3,3) | (4,4) |
| Obstacles | (1,1), (2,1) | (1,0), (1,1), (2,3) |

The test cases are stored in `inputPS07.txt` using this format:

```text
Grid Size: 4 4
Start: 0 0
Goal: 3 3
Obstacles: (1,1), (2,1)
```

Separate multiple test cases with a blank line. Use `Obstacles: none` when the grid has no obstacles.

## Sample Output

The program writes a separate result for each test case to `outputPS07.txt`:

```text
Test Case 1
Goal Reached: Yes
Path: (0, 0) -> (0, 1) -> (0, 2) -> (0, 3) -> (1, 3) -> (2, 3) -> (3, 3)
Path Length: 6
Nodes Expanded: 6
```

The output displays whether the goal was reached, the path and path length when a path exists, and the number of nodes expanded during the search.

## Grid Example

| | 0 | 1 | 2 | 3 |
| --- | --- | --- | --- | --- |
| **0** | **S** | . | . | . |
| **1** | **•** | **#** | . | . |
| **2** | **•** | **#** | . | . |
| **3** | **•** | **•** | **•** | **G** |

### Legend

- `S`: Start position
- `G`: Goal position
- `•`: Position included in the path
- `#`: Obstacle
- `.`: Open grid position

This example represents a `4 x 4` grid with:

- Start: `(0,0)`
- Goal: `(3,3)`
- Obstacles: `(1,1)` and `(1,2)`
- One possible path: `(0,0) -> (0,1) -> (0,2) -> (0,3) -> (1,3) -> (2,3) -> (3,3)`

## Running the Program

Requirements:

- Python 3

From the project directory, run:

```bash
python PS07_GBFS.py
```

The program reads `inputPS07.txt` and creates `outputPS07.txt`.

To run the additional cases in `additional_inputPS07.txt` without changing `PS07_GBFS.py`, run:

```bash
python run_additional_input.py
```

This creates `additional_outputPS07.txt`.