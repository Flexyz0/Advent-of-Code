
# Part 2

cosmos = open('input.txt').read().split('\n')

t = 0
cosmosAge = 1000000
galaxies = []
empty_rows = []
empty_cols = []

for row in range(len(cosmos)):
    if '#' in cosmos[row]:
        for col in range(len(cosmos[0])):
            if cosmos[row][col] == '#': galaxies.append((row, col))
    else: empty_rows.append(row)

for col in range(len(cosmos[0])):
    isEmpty = True
    for row in cosmos:
        if row[col] == '#':
            isEmpty = False
            break
    if isEmpty: empty_cols.append(col)

for gn in range(len(galaxies) - 1):
    galaxy = galaxies[gn]
    for gl in galaxies[gn:]:
        for x in range(min(galaxy[1], gl[1]), max(galaxy[1], gl[1])):
            t += cosmosAge if x in empty_cols else 1
        for y in range(min(galaxy[0], gl[0]), max(galaxy[0], gl[0])):
            t += cosmosAge if y in empty_rows else 1
print(f"{t}")