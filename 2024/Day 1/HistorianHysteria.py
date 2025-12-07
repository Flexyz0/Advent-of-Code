
# Part 1

t = 0
firstColumn = []
secondColumn = []

for line in open('input.txt'):
    a, b = line.split()
    firstColumn.append(int(a))
    secondColumn.append(int(b))

firstColumn.sort()
secondColumn.sort()

for i in range(len(firstColumn)):
    t += abs(firstColumn[i] - secondColumn[i])

print(f"Part 1 : {t}")

# Part 2

t = 0

for i in range(len(firstColumn)):
    amount = secondColumn.count(firstColumn[i])
    t += amount * firstColumn[i]

print(f"Part 2 : {t}")