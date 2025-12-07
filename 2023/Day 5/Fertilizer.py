
# Part 1

seeds, *maps = open('input.txt').read().split('\n\n')

seeds = list(map(int, seeds.split(':')[1].split()))

for mapping in maps:
    ranges = []
    for line in mapping.splitlines()[1:]:
        ranges.append(list(map(int, line.split())))
    newList = []
    for seed in seeds:
        for dest, src, length in ranges:
            if src <= seed < src + length:
                newList.append(seed - src + dest)
                break
        else:
            newList.append(seed)
    seeds = newList

print(f"Part 1 : {min(seeds)}")