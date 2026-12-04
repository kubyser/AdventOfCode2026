from functools import reduce

def checkRepeatingPattern(pattern, barcode):
    startPos = len(pattern)
    while startPos < len(barcode):
        endPos = startPos + len(pattern)
        if endPos > len(barcode):
            endPos = len(barcode)
        portion = barcode[startPos:endPos]
        for pos in range(len(portion)):
            if portion[pos] == '?':
                continue
            if pattern[pos] == '?':
                pattern = pattern[:pos] + portion[pos] + pattern[pos+1:]
                continue
            if portion[pos] != pattern[pos]:
                return False
        startPos += len(pattern)
    return True

def findShortestPattern(barcode):
    pattern = barcode[0]
    while len(pattern) < len(barcode):
        if checkRepeatingPattern(pattern, barcode):
            return pattern
        pattern += barcode[len(pattern)]
    return pattern

barcodes = [l.strip() for l in open("resources/day4_input.txt", "r").readlines()]
sumLengths = 0
for barcode in barcodes:
    pattern = findShortestPattern(barcode)
    sumLengths += len(pattern)
print(f'Part 1: {sumLengths}')
barcode = reduce(lambda x,y: x + y, barcodes)
sumLengths = len(findShortestPattern(barcode))
print(f'Part 2: {sumLengths}')