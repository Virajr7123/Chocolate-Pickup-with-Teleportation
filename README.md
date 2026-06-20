# Problem Statement

You are given an N × M matrix `grid`, where `grid[i][j]` represents the number of chocolates available at position `(i, j)`. You have two robots collecting chocolates, starting from:

- Robot #1 at top-left corner `(0, 0)`.
- Robot #2 at top-right corner `(0, M - 1)`.

Both robots move down simultaneously while following the rules:

- From `(i, j)`, a robot can move to `(i+1, j-1)`, `(i+1, j)`, or `(i+1, j+1)`.
- If both robots land on the same cell, only one collects chocolates.
- **Teleportation Portals:** Some cells contain portals, marked as `-1`. If a robot lands on a portal, it is instantly teleported to a random cell in the next row. *(Teleportation happens before collecting chocolates.)*
- The robots must reach the bottom row.
- Maximize the total chocolates collected.

## Input Format

The first line contains two integers `N` and `M`, the number of rows and columns in the grid.

The next `N` lines each contain `M` space-separated integers, representing the grid, where:

- `grid[i][j]` is the number of chocolates at position `(i, j)`.
- A cell with `-1` represents a teleportation portal.

## Output Format

Print a single integer, the maximum number of chocolates that can be collected by both robots combined.

## Constraints

- `2 ≤ N, M ≤ 70`
- `0 ≤ grid[i][j] ≤ 100` *(except portals marked as `-1`)*

## Sample Testcase 0

### Testcase Input

```text
4 4
1 2 3 4
5 6 7 8
9 10 11 12
13 14 15 16
```

### Testcase Output

```text
73
```

### Explanation

Robot 1: `(0,0)=1 → (1,1)=6 → (2,2)=11 → (3,3)=16 → sum = 34`

Robot 2: `(0,3)=4 → (1,3)=8 → (2,3)=12 → (3,2)=15 → sum = 39`

They never share a cell, so total = `34 + 39 = 73`.

## Sample Testcase 1

### Testcase Input

```text
3 3
1 2 3
4 5 6
7 8 9
```

### Testcase Output

```text
32
```

### Explanation

Robot 1: `(0,0)=1 → (1,1)=5 → (2,2)=9 → sum = 15`

Robot 2: `(0,2)=3 → (1,2)=6 → (2,1)=8 → sum = 17`

They never share a cell, so total = `15 + 17 = 32`.
