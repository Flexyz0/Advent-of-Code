
# Part 1

t = 0
def checkQueue(queue, instruction):
    instruction = instruction.split('|')
    if queue.index(instruction[0]) < queue.index(instruction[1]):
        return True
    return False

opened = open("Day 5/input.txt").read().split('\n\n')
instructions = opened[0].split('\n')
queues = opened[1].split('\n')
incorrect_queues = []

for line in queues:
    line = line.split(',')
    is_correct = True
    for i in range(len(line)):
        for inst in instructions:
            if inst.startswith(line[i] + '|') and inst.split('|')[1] in line:
                if not checkQueue(line, inst):
                    is_correct = False
            else: continue
    if is_correct:
        t += int(line[(len(line) // 2)])
    else:
        incorrect_queues.append(line)

print(f"Part 1: {t}")

# Part 2

t = 0

for line in incorrect_queues:
    weights = {}
    for i in range(len(line)):
        weights[line[i]] = 0
    for i in range(len(line)):
        for inst in instructions:
            if inst.startswith(line[i] + '|') and inst.split('|')[1] in line:
                weights[inst.split('|')[0]] += 1
                weights[inst.split('|')[1]] -= 1
            else: continue
    sorted_weights = dict(sorted(weights.items(), key=lambda item: item[1], reverse=True))
    sorted_list = list(sorted_weights.keys())
    t += int(sorted_list[(len(sorted_list) // 2)])

print(f"Part 2: {t}")
