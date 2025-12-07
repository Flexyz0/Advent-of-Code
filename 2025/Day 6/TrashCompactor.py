
# Part 1

t = 0
opened = open("2025/Day 6/input.txt", "r").read().splitlines()
symbols = opened.pop().split()

for problem in range(len(opened[0].split())):
    total = 0
    for line in opened:
        if total == 0:
            total = int(line.split()[problem])
        elif symbols[problem] == '+':
            total += int(line.split()[problem])
        elif symbols[problem] == '*':
            total *= int(line.split()[problem])
    t += total

print(f"Part 1: {t}")

# Part 2

t = 0
opened = open("2025/Day 6/input.txt", "r").read().splitlines()
symbols = list(i for i in opened.pop())

for symbol in range(len(symbols)):
    if symbols[symbol] in ('+', '*'):
        total = 0
        indexes = [symbol] + list(x for x in range(symbol, symbol + 4) if symbols[x] not in ('+', '*'))
        for index in indexes:
            number = ''
            for line in opened:
                try:
                    number += str(int(line[index]))
                except ValueError: continue
            if number == '': continue
            if total == 0:
                total = int(number)
            elif symbols[symbol] == '+':
                total += int(number)
            elif symbols[symbol] == '*':
                total *= int(number)
        t += total
    else: continue

print(f"Part 2: {t}")