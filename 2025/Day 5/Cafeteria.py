
# Part 1

t = 0
freshes = set()
opened = open("2025/Day 5/input.txt", "r").read()

for line in opened.split('\n\n')[0].split('\n'):
    freshes.add((int(line.split('-')[0]), int(line.split('-')[1])))

for line in opened.split('\n\n')[1].split('\n'):
    for lst in freshes:
        if lst[0] <= int(line) <= lst[1]:
            t += 1
            break

print(f"Part 1: {t}")

# Part 2

t = 0
freshes = list()

for line in opened.split('\n\n')[0].split('\n'):
    freshes.append((int(line.split('-')[0]), int(line.split('-')[1])))
freshes.sort()
last = None

for lo, hi in freshes:
    if last is None:
        last = (lo, hi)
    elif last[1] < lo:
        t += last[1] - last[0] + 1
        last = (lo, hi)
    else:
        last = (last[0], max(last[1], hi))

t += last[1] - last[0] + 1

print(f"Part 2: {t}")