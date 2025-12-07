
# Part 1

t = 0

for line in open('input.txt'):
    digits = [ch for ch in line if ch.isdigit()]
    t += int(digits[0] + digits[-1])

print(f"Part 1 : {t}")

# Part 2

t = 0
numbers = ['one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine']
equals = ['1', '2', '3', '4', '5', '6', '7', '8', '9']

for line in open('input.txt'):
    for x in range(len(line)):
        for j in range(len(numbers)):
            if(line[x:].startswith(numbers[j])): line = line.replace(numbers[j][:len(numbers[j])-1], equals[j])
    digits = [char for char in line if char.isdigit()]
    t += int(digits[0] + digits[-1])

print(f"Part 2 : {t}")