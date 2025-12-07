
# Part 1

def count_adjacent(i, j, grid, height, width):
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1),
                  (-1, -1), (-1, 1), (1, -1), (1, 1)]
    count = 0

    for di, dj in directions:
        ni, nj = i + di, j + dj
        if 0 <= ni < height and 0 <= nj < width:
            if grid[ni][nj] == "@":
                count += 1
    return count

grid = []
t = 0

for line in open("2025/Day 4/input.txt"):
    grid.append([x for x in line.strip()])
height = len(grid)
width = len(grid[0])

for i in range(height):
    for j in range(width):
        if grid[i][j] == ".":
            continue
        adjacents = 0
        if grid[i][j] == "@":
            adjacents = count_adjacent(i, j, grid, height, width)
            if (adjacents < 4): t += 1

print(f"Part 1: {t}")

# Part 2

t = 0

while True:
    current = 0
    for i in range(height):
        for j in range(width):
            if grid[i][j] == ".":
                continue
            adjacents = 0
            if grid[i][j] == "@":
                adjacents = count_adjacent(i, j, grid, height, width)
                if (adjacents < 4):
                    current+= 1
                    grid[i][j] = "."
    if current > 0:
        t += current
    else: break

print(f"Part 2: {t}")