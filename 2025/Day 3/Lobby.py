
# Part 1

t = 0

for line in open("2025/Day 3/input.txt"):
    batteries = [int(x) for x in line.strip()]
    first = max(batteries[:-1])
    position = batteries.index(first)
    second = max(batteries[position + 1:])
    t += int(str(first) + str(second))

print(f"Part 1: {t}")

# Part 2

t = 0

for line in open("2025/Day 3/input.txt"):
    batteries = [int(x) for x in line.strip()]
    voltage = ""
    position = 0
    for i in range(12):
        voltage += str(max(batteries[position:len(batteries) -11 + i]))
        position = batteries.index(int(voltage[-1]), position) + 1
    t += int(voltage)

print(f"Part 2: {t}")