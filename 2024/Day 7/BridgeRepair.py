import itertools

# Part 1

t = 0

for line in open("Day 7/input.txt"):
    total = int(line.split(': ')[0])
    numbers = line.split(': ')[1].split()
    for multiplies in range(len(numbers)):
        positions = itertools.combinations(range(len(numbers)-1), multiplies)
        found = False
        for position in positions:
            current = 0
            for j in range(len(numbers)):
                if j-1 in position:
                    current *= int(numbers[j])
                else:
                    current += int(numbers[j])
            if current == total:
                t += total
                found = True
                break
        if found:
            break
print(f"Part 1: {t}")

# Part 2

t = 0

for line in open("Day 7/input.txt"):
    total = int(line.split(': ')[0])
    numbers = line.split(': ')[1].split()
    for multiplies in range(len(numbers)):
        positions = itertools.combinations(range(len(numbers)-1), multiplies)
        found = False
        for position in positions:
            currents = [0]
            for j in range(len(numbers)):
                if j-1 in position:
                    currentsLen = len(currents)
                    for k in range(currentsLen):
                        currents.append(int(str(currents[k]) + str(numbers[j])))
                        currents[k] *= int(numbers[j])
                else:
                    for k in range(len(currents)): currents[k] += int(numbers[j])
            if total in currents:
                t += total
                found = True
                break
        if found:
            break
print(f"Part 2: {t}")
