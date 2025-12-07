
# Part 1

location = [0, 0]
seen = set()
rotations = []
moveC = 0
moveR = -1

opened = open("Day 6/input.txt").read().split("\n")
for i in range(len(opened)):
    if "^" in opened[i]:
        location[0] = i
        location[1] = opened[i].index("^")
        seen.add((location[0], location[1]))
        break

while True:
    if location[0] + moveR < 0 or location[0] + moveR >= 130 or location[1] + moveC < 0 or location[1] + moveC >= 130: break
    if opened[location[0] + moveR][location[1] + moveC] == '#': moveC, moveR = -moveR, moveC
    else:
        location[0] += moveR
        location[1] += moveC
        seen.add((location[0], location[1]))

print(f"Part 1: {len(seen)}")

# Part 2

t = 0
wrong = 0

for point in seen:
    moveC = 0
    moveR = -1
    rotation = 0
    seen2 = []
    rotations = [[0]]
    for i in range(len(opened)):
        if "^" in opened[i]:
            location[0] = i
            location[1] = opened[i].index("^")
            seen2.append((location[0], location[1]))
            break
    while True:
        if location[0] + moveR < 0 or location[0] + moveR >= 130 or location[1] + moveC < 0 or location[1] + moveC >= 130:
            wrong += 1
            break
        if opened[location[0] + moveR][location[1] + moveC] == '#' or (location[0] + moveR, location[1] + moveC) == point:
            moveC, moveR = -moveR, moveC
            rotation += 1
            if rotation == 4: rotation = 0
        else:
            location[0] += moveR
            location[1] += moveC
            if ((location[0], location[1]) in seen2):
                if (rotation in rotations[seen2.index((location[0], location[1]))]):
                    t += 1
                    #print(f"{t}:{wrong}")
                    break
                else: rotations[seen2.index((location[0], location[1]))].append(rotation)
            else:
                seen2.append((location[0], location[1]))
                rotations.append([rotation])

print(f"Part 2: {t}")