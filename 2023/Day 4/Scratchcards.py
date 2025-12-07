
# Part 1

t = 0

for line in open('input.txt'):
    points = 0
    winnings = []
    numbers = []
    line = line.split(': ')[1].split(' | ')
    for i in line[0].split(' '): 
        if i != '': winnings.append(i)
    for i in line[1].split('\n')[0].split(' '):
        if i != '': numbers.append(i)
    for number in numbers:
        if number in winnings:
            if points == 0: points = 1
            else: points = points*2
    t += points

print(f"Part 1 : {t}")

# Part 2

t = 0
copies = {}

for line in open('input.txt'):
    copies[line.split(': ')[0].split(' ')[len(line.split(': ')[0].split(' ')) - 1]] = 1

for line in open('input.txt'):
    matches = 0
    cardId = int(line.split(': ')[0].split(' ')[len(line.split(': ')[0].split(' ')) - 1])
    winnings = []
    numbers = []
    line = line.split(': ')[1].split(' | ')
    for i in line[0].split(' '): 
        if i != '': winnings.append(i)
    for i in line[1].split('\n')[0].split(' '):
        if i != '': numbers.append(i)
    for number in numbers:
        if number in winnings: matches += 1
    for i in range(matches): 
        i += 1
        copies[str(cardId + i)] += copies[str(cardId)]
    t += copies[str(cardId)]
    
print(f"Part 2 : {t}")