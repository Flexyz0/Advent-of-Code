
# Part 1

t = 1

times, dists = open('input.txt').read().split('\n')

times = list(map(int, times.split(':')[1].split()))
dists = list(map(int, dists.split(':')[1].split()))

for time in range(len(times)):
    dest = dists[time]
    time = times[time]
    ways = 0
    for i in range(time):
        dist = i * (time - i)
        if dist >= dest: ways += 1
    t = t * ways

print(f"Part 1 : {t}")

# Part 2

time, dist = open('input.txt').read().split('\n')

time = int(''.join(list(map(str, time.split(':')[1].split()))))
dest = int(''.join(list(map(str, dist.split(':')[1].split()))))

ways = 0
for i in range(time):
    dist = i * (time - i)
    if dist >= dest: ways += 1

print(f"Part 2 : {ways}")