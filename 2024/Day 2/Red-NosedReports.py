
# Part 1

def is_correct(levels):
    inc = levels == sorted(levels)
    dec = levels == sorted(levels, reverse=True)

    if inc or dec:
        for i in range(0, len(levels)-1):
            if 1 <= abs(levels[i] - levels[i+1]) <= 3: continue
            else: return False
        return True
    else: return False

t = 0

for line in open('Day 2/input.txt'):
    levels = [int(x) for x in line.split()]
    if is_correct(levels): t += 1

print(f"Part 1 : {t}")

# Part 2

t = 0

for line in open('Day 2/input.txt'):
    levels = [int(x) for x in line.split()]
    correct = is_correct(levels)
    if not correct:
        for i in range(0, len(levels)):
            correct = is_correct(levels[:i] + levels[i+1:])
            if correct: break
        if correct: t += 1
    else: t += 1

print(f"Part 2 : {t}")