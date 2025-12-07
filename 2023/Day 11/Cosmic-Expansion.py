
# Part 1

t = 0
rowsExpanded = ''
expanded = []
galaxies = []

for line in open('input.txt'): 
    if '#' not in line:
        rowsExpanded += line
        rowsExpanded += line
    else:
        rowsExpanded += line

for col in range(len(rowsExpanded.split('\n')[0])):
    isEmpty = True
    for line in rowsExpanded.split('\n'):
        if line[col] == '#': isEmpty = False
    if isEmpty:
        for row in range(len(rowsExpanded.split('\n'))):
            expanded[row].append('.')
            expanded[row].append('.')
    else:
        for row in range(len(rowsExpanded.split('\n'))):
            if(col == 0):
                expanded.append([])
            expanded[row].append(rowsExpanded.split('\n')[row][col])
            #if rowsExpanded.split('\n')[row][col] == '#': galaxies.append((row, col))

for row in range(len(expanded)):
    for col in range(len(expanded[row])):
        if expanded[row][col] == '#': galaxies.append((row, col))

for gn in range(len(galaxies) - 1):
    galaxy = galaxies[gn]
    for gl in galaxies[gn:]:
        t += abs(galaxy[0] - gl[0]) + abs(galaxy[1] - gl[1])
print(t)