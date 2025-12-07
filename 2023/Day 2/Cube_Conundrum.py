
# Part 1

t = 0

for line in open('input.txt'):
    game = True
    lineParse = line.split(': ')
    gameCode = lineParse[0].split(' ')[1]
    for set in lineParse[1].split('; '):
        bag = {
            'red': 12,
            'green': 13,
            'blue': 14,
        }
        for cubes in set.split(', '):
            bag[cubes.split(' ')[1].split('\n')[0]] -= int(cubes.split(' ')[0])
        if bag['blue'] < 0 or bag['green'] < 0 or bag['red'] < 0: game = False
    if game == True: t += int(gameCode)
print(f"Part 1 : {t}")

# Part 2

t = 0
for line in open('input.txt'):
    lineParse = line.split(': ')
    bag = {
        'red': 0,
        'green': 0,
        'blue': 0,
    }
    for set in lineParse[1].split('; '):
        for cubes in set.split(', '):
            if bag[cubes.split(' ')[1].split('\n')[0]] < int(cubes.split(' ')[0]): bag[cubes.split(' ')[1].split('\n')[0]] = int(cubes.split(' ')[0])
    t += bag['blue'] * bag['green'] * bag['red']
print(f"Part 2 : {t}")