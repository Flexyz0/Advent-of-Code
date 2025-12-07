
# Part 1

antinodes = set()
opened = open("Day 8/input.txt").read().split('\n')
cols = len(opened[0])
rows = len(opened)

for i in range(rows):
    for char in opened[i]:
        if char != ".":
            for j in range(i + 1, rows):
                if char in opened[j]:
                    x = opened[j].index(char) - opened[i].index(char)
                    y = j - i
                    if (j + y < rows and j + y >= 0 and opened[j].index(char) + x < cols and opened[j].index(char) + x >= 0):
                        antinodes.add((opened[j].index(char) + x, j + y))
                    if (i - y < rows and i - y >= 0 and opened[i].index(char) - x < cols and opened[i].index(char) - x >= 0):
                        antinodes.add((opened[i].index(char) - x, i - y))

print(f"Part 1: {len(antinodes)}")

# Part 2

antinodes = set()

for i in range(rows):
    for char in opened[i]:
        if char != ".":
            for j in range(i + 1, rows):
                if char in opened[j]:
                    antinodes.add((opened[j].index(char), j))
                    antinodes.add((opened[i].index(char), i))
                    x, initialX = opened[j].index(char) - opened[i].index(char), opened[j].index(char) - opened[i].index(char)
                    y, initialY = j - i, j - i
                    while True:
                        if (j + y < rows and j + y >= 0 and opened[j].index(char) + x < cols and opened[j].index(char) + x >= 0):
                            antinodes.add((opened[j].index(char) + x, j + y))
                            x+=initialX
                            y+=initialY
                        else: break
                    x = opened[j].index(char) - opened[i].index(char)
                    y = j - i
                    while True:                    
                        if (i - y < rows and i - y >= 0 and opened[i].index(char) - x < cols and opened[i].index(char) - x >= 0):
                            antinodes.add((opened[i].index(char) - x, i - y))
                            x+=initialX
                            y+=initialY
                        else: break

print(f"Part 2: {len(antinodes)}")