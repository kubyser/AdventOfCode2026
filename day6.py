from functools import reduce
from math import sqrt

lines = [l.strip() for l in open("resources/day6_input.txt", "r").readlines()]
data = {}
for line in lines:
    parts = line.split("-")
    data[parts[0]] = parts[1].split(",")
for d in set(data):
    for v in data[d]:
        if v not in data:
            data[v] = [d]
        else:
            if d not in data[v]:
                data[v].append(d)
print(data)

def findElementsAtDistanceX(start, distance, path = None):
    if path is None:
        path = {}
    path[start] = distance
    if distance == 0:
        return {start}
    elements = set()
    for v in data[start]:
        if v not in path or path[v] < distance:
            path[v] = distance
            elements = elements.union(findElementsAtDistanceX(v, distance - 1, path))
    return elements

def findDiagonal(start, visited = None):
    if visited is None:
        visited = set()
    visited.add(start)
    unvisited = [v for v in data[start] if v not in visited]
    visited.update(unvisited)
    commonNeighborOfUnvisited = reduce(lambda x,y: x.intersection(y), [data[v] for v in unvisited])
    commonNeighborOfUnvisited.remove(start)
    if len(commonNeighborOfUnvisited) > 1:
        print("ERROR: Multiple common neighbors found")
        exit(-1)
    return commonNeighborOfUnvisited.pop()

def findDiagonalOfLengthX(start, distance):
    visited = set()
    pos = start
    for i in range(distance):
        pos = findDiagonal(pos, visited)
    return pos

lights = {}
plan = {}

def getUnknownNeighbors(pos):
    return [v for v in data[pos] if v not in lights]

def getKnownNeighbors(pos):
    return [v for v in data[pos] if v in lights]

def addNode(value, pos):
    lights[value] = pos
    plan[pos] = value

def addCoord(a, b):
    return (a[0] + b[0], a[1] + b[1])

def followEdge(start, increment):
    pos = start
    while True:
        unknownNeighbors = getUnknownNeighbors(pos)
        if len(unknownNeighbors) < 2:
            break
        next = [a for a in unknownNeighbors if len(data[a]) < 4]
        if len(next) > 1:
            print("ERROR: Multiple unknown neighbors found")
            exit(-1)
        addNode(next[0], addCoord(lights[pos], increment))
        pos = next[0]

def followXEdge(start, size):
    pos = start
    while True:
        xPos, yPos  = lights[pos]
        if xPos == size - 1:
            break
        linkedItem = plan[(xPos + 1, yPos - 1)]
        next = [a for a in getUnknownNeighbors(pos) if linkedItem in data[a]]
        addNode(next[0], addCoord(lights[pos], (1, 0)))
        pos = next[0]



print(len(data))
size = int(sqrt(len(data)))
print(size)
corners = [a for a in data if len(data[a]) == 2]
print(corners)

start = corners[0]
addNode(start, (0, 0))
xNext = data[start][0]
yNext = data[start][1]
addNode(xNext, (1, 0))
followEdge(xNext, (1, 0))
print(f"After first edge: {lights}")
addNode(yNext, (0, 1))
followEdge(yNext, (0, 1))
print(f"After Y edge: {lights}")
for yPos in range(1, size):
    pos = plan[(0, yPos)]
    followXEdge(pos, size)
    print(f"After X edge at yPos {yPos}: {lights}")

print(lights)
print(f"Central: {plan[(size // 2, size // 2)]}")
print(f"1: {lights['1']}, 2: {lights['2']}, 3: {lights['3']}")
print(f"current 2026: {lights['2026']}")
relX = lights['2026'][0] - lights['1'][0]
relY = lights['2026'][1] - lights['1'][1]

newX = 47 - relX
newY = 30 - relY

print(f"2026 should be at: {newX}, {newY}")

# distanceToCenter = size // 2
# pos = findDiagonalOfLengthX(corners[0], distanceToCenter)
#print(f"Center: {pos}")
