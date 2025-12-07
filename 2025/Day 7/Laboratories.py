
# Part 1

t = 0
beams = []
opened = open("2025/Day 7/input.txt", "r").read().splitlines()

for i in range(len(opened)):
    if i == 0:
        beams.append({opened[i].index("S")})
    else:
        beams.append(set())
        for j in beams[i - 1]:
            if opened[i][j] == "^":
                t += 1
                beams[i].add(j-1)
                beams[i].add(j+1)
            else:
                beams[i].add(j)

print(f"Part 1: {t}")

# Part 2

beams = []

for i in range(len(opened)):
    if i == 0:
        beams.append({opened[i].index("S"): 1})
    else:
        beams.append(dict())
        for j in beams[i - 1].keys():
            if opened[i][j] == "^":
                if j-1 not in beams[i]:
                    beams[i][j-1] = 1*beams[i - 1][j]
                else:
                    beams[i][j-1] += 1*beams[i - 1][j]
                if j+1 not in beams[i]:
                    beams[i][j+1] = 1*beams[i - 1][j]
                else:
                    beams[i][j+1] += 1*beams[i - 1][j]
            else:
                if j not in beams[i]:
                    beams[i][j] = 1*beams[i - 1][j]
                else:
                    beams[i][j] += 1*beams[i - 1][j]

print(f"Part 2: {sum(beams[-1].values())}")