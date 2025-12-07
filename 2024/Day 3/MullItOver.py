
# Part 1

t = 0

for line in open("Day 3/input.txt"):
    line = line.split("mul(")
    for i in range(0, len(line)):
        try:
            testCase = int(line[i][0])
            if isinstance(testCase, int):
                line[i] = line[i].split(")")[0].split(",")
                t += int(line[i][0]) * int(line[i][1])
        except:
            continue

print(t)

# Part 2

t = 0

opened = open("Day 3/input.txt").read().replace("\n", "")
for part in opened.split("do()"):
    part = part.split("don't()")[0]
    part = part.split("mul(")
    for i in range(0, len(part)):
        try:
            testCase = int(part[i][0])
            if isinstance(testCase, int):
                part[i] = part[i].split(")")[0].split(",")
                t += int(part[i][0]) * int(part[i][1])
        except:
            continue
print(t)