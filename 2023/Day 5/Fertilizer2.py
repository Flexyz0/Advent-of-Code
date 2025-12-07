
# Part 2

inputs, *maps = open('input.txt').read().split('\n\n')

inputs = list(map(int, inputs.split(':')[1].split()))

seeds = []

for i in range(0, len(inputs), 2):
    seeds.append((inputs[i], inputs[i] + inputs[i + 1]))

for mapping in maps:
    ranges = []
    for line in mapping.splitlines()[1:]:
        ranges.append(list(map(int, line.split())))
    newList = []
    while len(seeds) > 0:
        start, end = seeds.pop()
        for dest, src, length in ranges:
            newStart = max(start, src)
            newEnd = min(end, src + length)
            if newStart < newEnd:
                newList.append((newStart - src + dest, newEnd - src + dest))
                if newStart > start:
                    seeds.append((start, newStart))
                if end > newEnd:
                    seeds.append((newEnd, end))
                break
        else:
            newList.append((start, end))
    seeds = newList

print(f"Part 2 : {min(seeds)[0]}")