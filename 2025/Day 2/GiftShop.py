
# Part 1

t = 0

for rangeLine in open("2025/Day 2/input.txt").read().split(','):
    start, end = map(int, rangeLine.split('-'))
    for i in range(start, end + 1):
        i = str(i)
        if (len(i)) % 2 == 0:
            firstHalf = i[:len(i)//2]
            secondHalf = i[len(i)//2:]
            if firstHalf == secondHalf:
                t += int(i)

print(f"Part 1: {t}")

# Part 2

t = 0

for rangeLine in open("2025/Day 2/input.txt").read().split(','):
    start, end = map(int, rangeLine.split('-'))
    for i in range(start, end + 1):
        i = str(i)
        for l in range(len(i)):
            if i.count(i[:l])*l == len(i):
                t += int(i)
                break

print(f"Part 2: {t}")