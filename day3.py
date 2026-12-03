forestMap = [l.strip() for l in open('resources/day3_input.txt', 'r').readlines()]
width = len(forestMap[0])
height = len(forestMap)

def getTreeAt(x, y):
    if x < 0 or x >= width or y < 0 or y>= height:
        return False
    return forestMap[y][x] == '#'

numSquares = 0
numRotatedSquares = 0
for y1 in range(height):
    for x1 in range(width):
        if not getTreeAt(x1, y1):
            continue
        for y2 in range(y1, height):
            for x2 in range(x1 + 1, width):
                if not getTreeAt(x2, y2):
                    continue
                sizeX = x2 - x1
                sizeY = y2 - y1
                if getTreeAt(x1 - sizeY, y1 + sizeX) and getTreeAt(x2 - sizeY, y2 + sizeX):
                    numRotatedSquares += 1
                    if y1 == y2:
                        numSquares += 1
                    #print(f"x1,y1 {x1},{y1} x2,y2 {x2},{y2} sizeX {sizeX} sizeY {sizeY}")
print(f"Squares: {numSquares}")
print(f"Including rotated squares: {numRotatedSquares}")
