def readFileAsListOfIntegers(fileNamePrefix):
    with open("resources/" + fileNamePrefix + "_input.txt", "r") as f:
        data = [int(l.strip()) for l in f]
    return data