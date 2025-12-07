
# Part 1

prompt = open('input.txt').read().split('\n\n')[0]
mapsO = open('input.txt').read().split('\n\n')[1].split('\n')
currentNode = 'AAA'
ghostsCurrent = []

i = 0
t = 0
maps = {}

for line in mapsO:
    maps[line.split(' = ')[0]] = line.split(' = ')[1][1:-1].split(', ')
    if line.split(' = ')[0].endswith('A'): ghostsCurrent.append(line.split(' = ')[0])

while currentNode != 'ZZZ':
    t += 1
    currentNode = maps[currentNode][0 if prompt[0] == 'L' else 1]
    prompt = prompt[1:] + prompt[0]

print(f"Part 1 : {t}")

# Part 2

t = 0

def nodeCheck(nodes):
    for node in nodes:
        if not node.endswith('Z'):
            return True
    return False

while nodeCheck(ghostsCurrent):
    t += 1
    for node in range(len(ghostsCurrent)):
        ghostsCurrent[node] = maps[ghostsCurrent[node]][0 if prompt[0] == 'L' else 1]
    prompt = prompt[1:] + prompt[0]

print(f"Part 2 : {t}")