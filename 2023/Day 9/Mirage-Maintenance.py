
# Part 1

t = 0
a = []

for line in open('input.txt'):
    lasts = []
    current = line.split()

    while len(current) != 0:
        lasts.append(int(current.pop()))
        for i in range(len(current)):
            if i == len(current) - 1:
                current[i] = int(lasts[-1]) - int(current[i])
            else:
                current[i] = int(current[i + 1]) - int(current[i])
    for last in lasts:
        t += last
print(f"Part 1 : {t}")

# Part 2

t = 0

for line in open('input.txt'):
    firsts = []
    current = line.split()

    while len(current) != 0:
        firsts.append(int(current[0]))
        for i in range(len(current)-1):
            current[i] = int(current[i + 1]) - int(current[i])
        current.pop()
    extrapolated = 0
    for first in firsts:
        extrapolated = first - extrapolated
    t += extrapolated
print(f"Part 2 : {t}")