# Test Report

**PS07 – Intelligent Robot Navigation Using Greedy Best-First Search**
AIMLCZG557 · Assignment 1 · Test input: `inputPS07.txt` (7 test cases) · Program: `PS07_GBFS_Submission.py`

## Conventions and verification

- Grid Size is width × height. A cell is (x, y), where x is the column and y is the row; the figures show y = 0 at the top.
- Moves are up, down, left and right. The frontier is ordered by h(n) = |x − xg| + |y − yg|; ties are broken by the smaller x, then the smaller y.
- Nodes Expanded counts nodes expanded before the goal is taken from the frontier.
- Each path was checked to start at the start, end at the goal, use only adjacent steps, stay in bounds and avoid obstacles. Goal reached / not reached was compared with an independent BFS, and for reachable cases the BFS shortest length was compared with the GBFS length.

## 1. Summary of results

| TC | Grid | Start | Goal | Obstacles | Goal reached | Path length | Nodes expanded | Result |
|:--:|:----:|:-----:|:----:|:---------:|:------------:|:-----------:|:--------------:|:------:|
| 1 | 4×4 | (0,0) | (3,3) | (1,1), (2,1) | Yes | 6 | 6 | **PASS** |
| 2 | 5×5 | (0,0) | (4,4) | (1,0), (1,1), (2,3) | Yes | 8 | 8 | **PASS** |
| 3 | 1×1 | (0,0) | (0,0) | none | Yes | 0 | 0 | **PASS** |
| 4 | 3×3 | (0,1) | (2,1) | (1,0), (1,1), (1,2) | No | N/A | 3 | **PASS** |
| 5 | 4×1 | (0,0) | (3,0) | none | Yes | 3 | 3 | **PASS** |
| 6 | 10×10 | (0,0) | (9,9) | none | Yes | 18 | 18 | **PASS** |
| 7 | 2×2 | (0,0) | (1,1) | (0,1), (0,1) | Yes | 2 | 2 | **PASS** |

**Overall: 7 of 7 test cases PASS.**

## 2. Detailed test cases

Grid legend: `S` = start, `G` = goal, `#` = obstacle, `*` = path found.

---

### Test Case 1 – 4×4 grid with two obstacles (given sample 1)

**Grid**
```
S . . .
* # # .
* . . .
* * * G
```

**Input**
```
Grid Size: 4 4
Start: 0 0
Goal: 3 3
Obstacles: (1,1), (2,1)
```

**Expected**
- Goal reached.
- Path avoids obstacles (1,1) and (2,1).
- Manhattan distance start to goal is 6, so a path of length 6 is the best possible.

**Actual**
```
Goal Reached: Yes
Path: (0, 0) -> (0, 1) -> (0, 2) -> (0, 3) -> (1, 3) -> (2, 3) -> (3, 3)
Path Length: 6
Nodes Expanded: 6
```

**Remarks**
- At the start, (1,0) and (0,1) both have h = 5. Ties go to the smaller x, so the robot moves to (0,1).
- h falls by 1 at every step, so there is no backtracking: 6 nodes expanded for 6 steps.
- Verified: every step is adjacent and obstacle-free; length equals the BFS optimum (6).

**Result: PASS**

---

### Test Case 2 – 5×5 grid with three obstacles (given sample 2)

**Grid**
```
S # . . .
* # . . .
* . . . .
* . # . .
* * * * G
```

**Input**
```
Grid Size: 5 5
Start: 0 0
Goal: 4 4
Obstacles: (1,0), (1,1), (2,3)
```

**Expected**
- Goal reached.
- Path avoids obstacles (1,0), (1,1) and (2,3).
- Manhattan distance is 8, so a path of length 8 is the best possible.

**Actual**
```
Goal Reached: Yes
Path: (0, 0) -> (0, 1) -> (0, 2) -> (0, 3) -> (0, 4) -> (1, 4) -> (2, 4) -> (3, 4) -> (4, 4)
Path Length: 8
Nodes Expanded: 8
```

**Remarks**
- (1,0) is blocked, so the only move from the start is to (0,1). Later ties are again broken by smaller x, so the robot follows the left column to (0,4) and then the bottom row.
- Obstacle (2,3) is never reached, so it does not affect this path.
- Verified: path is legal; length equals the BFS optimum (8).

**Result: PASS**

---

### Test Case 3 – 1×1 grid, start equals goal

**Grid**
```
S/G
```

**Input**
```
Grid Size: 1 1
Start: 0 0
Goal: 0 0
Obstacles: none
```

**Expected**
- Goal reached immediately.
- Path contains only the start cell, length 0, no nodes expanded.

**Actual**
```
Goal Reached: Yes
Path: (0, 0)
Path Length: 0
Nodes Expanded: 0
```

**Remarks**
- Smallest possible grid. The goal test succeeds as soon as the start node is taken from the frontier, so nothing is expanded.
- Verified: matches BFS (distance 0).

**Result: PASS**

---

### Test Case 4 – 3×3 grid, goal cut off by a wall (unreachable)

**Grid**
```
. # .
S # G
. # .
```

**Input**
```
Grid Size: 3 3
Start: 0 1
Goal: 2 1
Obstacles: (1,0), (1,1), (1,2)
```

**Expected**
- Goal not reached.
- The program terminates (no infinite loop) and reports that no path exists.

**Actual**
```
Goal Reached: No
Path: Not found
Path Length: N/A
Nodes Expanded: 3
```

**Remarks**
- The obstacles form a complete wall in column x = 1. Only the three cells of column x = 0 are reachable: (0,0), (0,1) and (0,2).
- All 3 are expanded, then the frontier is empty. The visited set prevents revisiting, so the search terminates.
- Verified: BFS also finds no path.

**Result: PASS**

---

### Test Case 5 – 4×1 strip (single row)

**Grid**
```
S * * G
```

**Input**
```
Grid Size: 4 1
Start: 0 0
Goal: 3 0
Obstacles: none
```

**Expected**
- Goal reached.
- Straight path along the row, length 3.

**Actual**
```
Goal Reached: Yes
Path: (0, 0) -> (1, 0) -> (2, 0) -> (3, 0)
Path Length: 3
Nodes Expanded: 3
```

**Remarks**
- The grid has one row, so at each cell the only valid move is towards increasing x; the other directions leave the grid or return to a visited cell.
- Verified: path is legal; length equals the BFS optimum (3).

**Result: PASS**

---

### Test Case 6 – 10×10 open grid

**Grid**
```
S . . . . . . . . .
* . . . . . . . . .
* . . . . . . . . .
* . . . . . . . . .
* . . . . . . . . .
* . . . . . . . . .
* . . . . . . . . .
* . . . . . . . . .
* . . . . . . . . .
* * * * * * * * * G
```

**Input**
```
Grid Size: 10 10
Start: 0 0
Goal: 9 9
Obstacles: none
```

**Expected**
- Goal reached.
- No obstacles, so the path length equals the Manhattan distance, 18.

**Actual**
```
Goal Reached: Yes
Path: (0, 0) -> (0, 1) -> (0, 2) -> (0, 3) -> (0, 4) -> (0, 5) -> (0, 6) -> (0, 7) -> (0, 8) -> (0, 9) -> (1, 9) -> (2, 9) -> (3, 9) -> (4, 9) -> (5, 9) -> (6, 9) -> (7, 9) -> (8, 9) -> (9, 9)
Path Length: 18
Nodes Expanded: 18
```

**Remarks**
- Two neighbours tie on h at every step; the smaller x wins, so the robot goes down column x = 0 first and then along the bottom row.
- Only 18 of the 100 cells are expanded, showing how directly the heuristic guides the search on an open grid.
- Verified: path is legal; length equals the BFS optimum (18).

**Result: PASS**

---

### Test Case 7 – 2×2 grid with a duplicated obstacle entry

**Grid**
```
S *
# G
```

**Input**
```
Grid Size: 2 2
Start: 0 0
Goal: 1 1
Obstacles: (0,1), (0,1)
```

**Expected**
- Goal reached.
- The duplicate obstacle is treated as a single obstacle at (0,1) and no error is raised.
- Path of length 2 around the obstacle.

**Actual**
```
Goal Reached: Yes
Path: (0, 0) -> (1, 0) -> (1, 1)
Path Length: 2
Nodes Expanded: 2
```

**Remarks**
- Obstacles are stored in a set, so the repeated entry collapses to one cell.
- The robot moves to (1,0) and then (1,1), avoiding (0,1).
- Verified: path is legal; length equals the BFS optimum (2).

**Result: PASS**

---

*End of report – 7 of 7 test cases PASS.*
