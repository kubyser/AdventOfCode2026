def appendNumber(s,n):
    return s * 10 + n

def multiplyByNumber(s, n):
    return s * n

def divideByNumber(s, n):
    return s // n

def replaceDigits(s, values):
    oldValue, newValue = values
    return int(str(s).replace(str(oldValue), str(newValue)))

def changeToOctal(s, value = None):
    return int(oct(s)[2:])

def removeRightmostDigit(s, value = None):
    return s // 10

buttons = []

def calculateNonRecursiveOutcomes(maxDepth = None):
    reachedNumbers = set()
    toProcess = [(0, 0)]
    while len(toProcess) > 0:
        s, depth = toProcess.pop()
        for button in buttons:
            func = button[0]
            value = button[1]
            newS = func(s, value)
            if (maxDepth is not None or newS not in reachedNumbers) and len(str(newS)) <= 4 and (maxDepth is None or depth + 1 <= maxDepth):
                reachedNumbers.add(newS)
                toProcess.append((newS, depth + 1))
    return reachedNumbers

buttonDescriptions = open("resources/day5_input.txt", "r").readline().strip().split(" ")

for b in buttonDescriptions:
    if b.startswith("[") and b.endswith("]"):
        button = b[1:-1]
        if button[0] == "*":
            buttons.append((multiplyByNumber, int(button[1:])))
        elif button[0] == "/":
            buttons.append((divideByNumber, int(button[1:])))
        elif button[1:3] == "->":
            buttons.append((replaceDigits, (int(button[0:1]), int(button[3:4]))))
        elif button == "oct":
            buttons.append((changeToOctal, None))
        elif button == "bksp":
            buttons.append((removeRightmostDigit, None))
        else:
            buttons.append((appendNumber, int(button)))
reachedNumbers = calculateNonRecursiveOutcomes(3)
productOfReachedNumbers = sum(reachedNumbers)
print(f"Part 1: {productOfReachedNumbers}")
reachedNumbers = calculateNonRecursiveOutcomes()
productOfReachedNumbers = sum(reachedNumbers)
print(f"Part 2: {productOfReachedNumbers}")
