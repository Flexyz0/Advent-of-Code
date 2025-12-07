
# Part 1

t = 0

current = 50
for line in open("2025/Day 1/input.txt"):
    line = line.strip()
    if line.startswith("R"):
        if current + int(line.split("R")[1]) >= 100:
            current = (current + int(line.split("R")[1]))
            while current >= 100:
                current -= 100
        else:
            current += int(line.split("R")[1])
    elif line.startswith("L"):
        if current - int(line.split("L")[1]) < 0:
            current = (current - int(line.split("L")[1]))
            while current < 0:
                current += 100
        else:
            current -= int(line.split("L")[1])
    if current == 0:
        t += 1

print(f"Part 1: {t}")

# Part 2

t = 0

current = 50
for line in open("2025/Day 1/input.txt"):
    line = line.strip()
    clicks = int(line[1:])
    for i in range(clicks):
        if line.startswith("R"):
            current += 1
            if current == 100:
                t += 1
                current = 0
        elif line.startswith("L"):
            current -= 1
            if current == -1:
                current = 99
            if current == 0:
                t += 1
    
print(f"Part 2: {t}")