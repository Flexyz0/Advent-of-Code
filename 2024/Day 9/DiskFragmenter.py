
# Part 1

t = 0
def fragment(disk, t, current):
    for i in range(len(disk)):
        while disk[-1] == '': disk.pop()
        #if all(x == '' for x in disk): break
        if i >= len(disk): break
        elif disk[i] == '': disk[i] = disk.pop()
        else: continue
    for i, x in enumerate(disk): t += i * x
    return t

indexes = list(int(x) for x in open("Day 9/input.txt").read().strip())
disk = []
current = 0

for i in range(len(indexes)):
    if i % 2 == 0:
        for j in range(indexes[i]):
            disk.append(current)
        current += 1
    else:
        for j in range(indexes[i]): disk.append('')
current = 0
print(f"Part 1: {fragment(disk, t, current)}")

# Part 2

indexes = list(int(x) for x in open("Day 9/input.txt").read().strip())
disk = []
diskStr = ''

for i in range(len(indexes)):
    if i % 2 == 0:
        for j in range(indexes[i]):
            disk.append(current)
            diskStr += str(9)
        current += 1
    else:
        for j in range(indexes[i]):
            disk.append('')
            diskStr += '.'

i = len(disk)-1
while i >= 0:
    print(len(disk), i)
    if disk[i] == '':
        disk.pop()
        i -= 1
        continue
    count = disk.count(disk[i])
    string = ''
    for j in range(count):
        string += '.'
    if string in diskStr:
        index = diskStr.find(string)
        diskStr = diskStr[:index] + string.replace('.', '_') + diskStr[index+len(string):]
        print(diskStr[index:index+len(string)], string)
        for k in range(0, len(string)):
            disk[index + k] = disk.pop(i)
        i -= len(string)
    else:
        i -= 1
print(diskStr)