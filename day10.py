lines = [l.strip() for l in open("resources/day10_input.txt", "r").readlines()]
regions = []

def findShortestPathToState(region, robotPositions, targetState):
    results = []
    for robot in robotPositions:
        visited = set()
        toVisit = [(robot, 0)]
        while True:
            if len(toVisit) == 0:
                print("Failed to find path to state")
                exit(-1)
            currentPos, currentDistance = toVisit.pop(0)
            if currentPos in visited:
                continue
            visited.add(currentPos)
            if region[currentPos[1]][currentPos[0]] == targetState:
                results.append(currentDistance)
                break
            for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                newX = currentPos[0] + dx
                newY = currentPos[1] + dy
                if newX < 0 or newY < 0 or newY >= len(region) or newX >= len(region[newY]):
                    continue
                if region[newY][newX] == '#':
                    continue
                toVisit.append(((newX, newY), currentDistance + 1))
    return results

def findBroadcastShortestPathToState(region, robotPositions, targetState):
    results = []
    visited = set()
    positions = tuple(robotPositions)
    toVisit = [(positions, 0)]
    while True:
        if len(toVisit) == 0:
            print("Failed to find path to state")
            exit(-1)
        currentPos, currentDistance = toVisit.pop(0)
        if currentPos in visited:
            continue
        visited.add(currentPos)
        if all(region[x[1]][x[0]] == targetState for x in currentPos):
            results.append(currentDistance)
            break
        for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            newPos = []
            for pos in currentPos:
                newX = pos[0] + dx
                newY = pos[1] + dy
                if newX < 0 or newY < 0 or newY >= len(region) or newX >= len(region[newY]):
                    newPos.append(pos)
                    continue
                if region[newY][newX] == '#':
                    newPos.append(pos)
                    continue
                newPos.append((newX, newY))
            toVisit.append((tuple(newPos), currentDistance + 1))
    return results


newRegion = []
newRobotPositions = []
for line in lines:
    if line == '':
        regions.append((newRegion, newRobotPositions))
        newRegion = []
        newRobotPositions = []
    else:
        newLine = ''
        for i, a in enumerate(line):
            if a == '@':
                newRobotPositions.append((i, 1))
                newLine += '.'
            else:
                newLine += a
        newRegion.append(newLine)
regions.append((newRegion, newRobotPositions))

print(regions)
result = 1
for region, robotPositions in regions:
    paths = findShortestPathToState(region, robotPositions, 'S')
    print(paths)
    result *= sum(paths)
print(result)

result = 1
for region in regions:
    paths = findBroadcastShortestPathToState(region[0], region[1], 'S')
    print(paths)
    result *= sum(paths)
print(result)




