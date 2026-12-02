import collections

PATTERN = 'roygbv'
program = open("resources/day2_input.txt", "r").readline().strip()
distances = {}
for a in PATTERN:
    for b in PATTERN:
        dist = PATTERN.index(b) - PATTERN.index(a)
        if dist <= 0:
            dist += len(PATTERN)
        if a in distances:
            distances[a][b] = dist
        else:
            distances[a] = {b: dist}
travelledDistance = 0
pos = 'r'
for p in program:
    travelledDistance += distances[pos][p]
    pos = p
print(travelledDistance)
counted = collections.Counter(program)
print(counted)
part2travelledDistance = sum(counted.values()) * len(PATTERN)
reversedPattern = PATTERN[:0:-1]
loopDistance = len(PATTERN) - 1
for a in reversedPattern:
    if a in counted:
        part2travelledDistance = part2travelledDistance + loopDistance - len(PATTERN)
        loopDistance = len(PATTERN) - 1
    else:
        loopDistance -= 1
print(part2travelledDistance)