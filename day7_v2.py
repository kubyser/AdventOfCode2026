from dataclasses import dataclass
from operator import truediv

AT = 'at'
BETWEEN = 'between'
FROM = 'from'
RELATIVE = 'relative'
lines = [l.strip() for l in open("resources/day7_input.txt", "r").readlines()]
data = {}
items ={}

def addOrCreateData(item, value):
    if item in data:
        data[item].add(value)
    else:
        data[item] = {value}

def addAt(item, coords):
    addOrCreateData(item, (AT, coords))

def addFrom(item, fromItem, dist):
    addOrCreateData(item, (FROM, fromItem, dist))
    addOrCreateData(fromItem, (FROM, item, (-dist[0], -dist[1])))

def addBetween(item, elems):
    addOrCreateData(item, (BETWEEN, elems))
    addOrCreateData(elems[0], (RELATIVE, item, elems[1]))
    addOrCreateData(elems[1], (RELATIVE, item, elems[0]))

def replaceAwithB(a, b):
    relA = data[a]
    relB = data[b]
    relB.update(relA)
    toRemove = [x for x in relB if x[0] == FROM and x[1] in (a, b)]
    for v in toRemove:
        if v[2] != (0, 0):
            print(f"Unexpected FROM relation in replacement {relA} {relB}")
            exit(-1)
        relB.remove(v)
    data.pop(a)
    for item in data:
        replaced = False
        newFullRel = set()
        for rel in data[item]:
            if a in rel[1:] or (rel[0] == BETWEEN and a in rel[1]):
                if rel[0] == FROM:
                    newRel = (FROM, b, rel[2])
                elif rel[0] == BETWEEN:
                    newRel = (BETWEEN, (b if rel[1][0] == a else rel[1][0], b if rel[1][1] == a else rel[1][1]))
                    if (BETWEEN, (newRel[1][1], newRel[1][0])) in data[item]:
                        newRel = None
                elif rel[0] == RELATIVE:
                    newRel = (RELATIVE, b if rel[1] == a else rel[1], b if rel[2] == a else rel[2])
                else:
                    print(f"Unexpected match in replacement {relA} {relB}")
                    exit(-1)
                if newRel is not None:
                    newFullRel.add(newRel)
                replaced = True
            else:
                newFullRel.add(rel)
        if replaced:
            data[item] = newFullRel

def negative(coords):
    return (-coords[0], -coords[1])

def removeLinkedFroms():
    while True:
        replaced = False
        for item in data:
            if len(data[item]) == 2 and all(x[0] == FROM for x in data[item]):
                rel = list(data[item])
                a = rel[0][1]
                b = rel[1][1]
                newDistBFromA = (rel[0][2][0] - rel[1][2][0], rel[0][2][1] - rel[1][2][1])
                data[a].remove((FROM, item, negative(rel[0][2])))
                data[b].remove((FROM, item, negative(rel[1][2])))
                addFrom(b, a, newDistBFromA)
                data.pop(item)
                replaced = True
                break
        if not replaced:
            break

def lookForParallels():
    for item in data:
        betweens = [a for a in data[item] if a[0] == BETWEEN]
        for bw in betweens:
            a, b = bw[1][0], bw[1][1]
            a2 = None
            b2 = None
            if a in data:
                fra = [x for x in data[a] if x[0] == FROM]
                if len(fra) > 0:
                    a2 = fra[0][1]
            if b in data:
                frb = [x for x in data[b] if x[0] == FROM]
                if len(frb) > 0:
                    b2 = frb[0][1]
            if a2 is not None and b2 is not None:
                relab = [x for x in data[a2] if x[0] == RELATIVE and x[2] == b2]
                if len(relab) > 0:
                    mid2 = relab[0][1]
                    #print(f"Found parallelogram: {item} is BETWEEN {a} and {b}, {mid2} is between {a2} and {b2}, {fra[0]} {frb[0]}")
                    if fra[0][2] != frb[0][2]:
                        print(f"Different distances in parallelogram: {fra[0][2]} {frb[0][2]}")
                        exit(-1)
                    dist = negative(fra[0][2])
                    addFrom(item, mid2, dist)

def removeZeroFroms():
    while True:
        replaced = False
        for item in data:
            zeroFroms = [x for x in data[item] if x[0] == FROM and x[2] == (0, 0)]
            if len(zeroFroms) > 0:
                rel = zeroFroms[0]
                #print(f"Found FROM with zero distance for {item}: {rel}")
                toReplace = [item, rel[1]]
                toReplace.sort()
                replaceAwithB(toReplace[0], toReplace[1])
                replaced = True
                break
        if not replaced:
            break

def findLinkedBetweens():
    while True:
        replaced = False
        for item in data:
            betweens = [a for a in data[item] if a[0] == BETWEEN]
            if len(betweens) > 1:
                for i in range(len(betweens) - 1):
                    rel1 = betweens[i]
                    for j in range(i+1, len(betweens)):
                        rel2 = betweens[j]
                        link = rel1[1][0] if rel1[1][0] in rel2[1] else (rel1[1][1] if rel1[1][1] in rel2[1] else None)
                        if link is not None:
                            #print(f"Found linked between in {item}: {rel1} {rel2}")
                            otherElements = [a for a in rel1[1] if a != link] + [a for a in rel2[1] if a != link]
                            toReplace = [otherElements[0], otherElements[1]]
                            toReplace.sort()
                            replaceAwithB(otherElements[0], otherElements[1])
                            replaced = True
                            break
                    if replaced:
                        break
            if replaced:
                break
        if not replaced:
            break

def findLinkedFromsAndRelatives():
    while True:
        replaced = False
        for item in data:
            listRel = list(data[item])
            for i in range(len(listRel) - 1):
                rel1 = listRel[i]
                for j in range(i+1, len(listRel)):
                    rel2 = listRel[j]
                    op = rel1[0]
                    if rel2[0] == op:
                        if op in (FROM, RELATIVE) and rel1[2] == rel2[2]:
                            print(f"Found duplicate {op} in {item}: {rel1}, {rel2}")
                            toReplace = [rel1, rel2]
                            toReplace.sort(key=lambda x: x[1])
                            data[item].remove(toReplace[0])
                            replaceAwithB(toReplace[0][1], toReplace[1][1])
                            replaced = True
                            break
                if replaced:
                    break
            if replaced:
                break
        if not replaced:
            break

def newSimplifyData():
    #removeLinkedFroms()
    lookForParallels()
    #removeZeroFroms()
    findLinkedBetweens()
    findLinkedFromsAndRelatives()





finalMap = {}

def reduceData():
    watched = {'VJTNQC', 'TGVFMN', 'WGN', 'MWG', 'GCNRV'}
    while True:
        reduced = False
        for item in data:
            for rel in data[item]:
                op = rel[0]
                if op == AT:
                    if item in watched:
                        print(f"Reducing {item} at {rel[1]}")
                    finalMap[item] = rel[1]
                    data.pop(item)
                    reduced = True
                    break
                elif op == BETWEEN:
                    a = rel[1][0]
                    b = rel[1][1]
                    if a in finalMap and b in finalMap:
                        if item in watched:
                            print(f"Reducing {item} between {a} and {b}")
                        ac = finalMap[a]
                        bc = finalMap[b]
                        if (ac[0] + bc[0]) % 2 != 0 or (ac[1] + bc[1]) % 2 != 0:
                            print(f"Cannot reduce {item} between {a} and {b}: {ac} {bc}")
                        #    exit(-1)
                        finalMap[item] = ((ac[0] + bc[0]) / 2, (ac[1] + bc[1]) / 2)
                        data.pop(item)
                        reduced = True
                        break
                elif op == FROM:
                    fromItem = rel[1]
                    dist = rel[2]
                    if fromItem in finalMap:
                        if item in watched:
                            print(f"Reducing {item} from {fromItem} with distance {dist}")
                        fc = finalMap[fromItem]
                        finalMap[item] = (fc[0] + dist[0], fc[1] + dist[1])
                        data.pop(item)
                        reduced = True
                        break
                elif op == RELATIVE:
                    a = rel[1]
                    b = rel[2]
                    if a in finalMap and b in finalMap:
                        if item in watched:
                            print(f"Reducing {item} relative to {a} and {b}")
                        ac = finalMap[a]
                        bc = finalMap[b]
                        finalMap[item] = (ac[0] + (ac[0] - bc[0]), ac[1] + (ac[1] - bc[1]))
                        data.pop(item)
                        reduced = True
                        break
                else:
                    print(f"Unknown operation {op}")
                    exit(-1)
            if reduced:
                break
        if not reduced:
            break



for line in lines:
    p1 = line.split(" is ")
    node = p1[0]
    p2 = p1[1].split(" ")
    if p2[0] == "at":
        coords = tuple(int(i) for i in p2[1].split(","))
        addAt(node, coords)
    elif p2[0] == "between":
        addBetween(node, (p2[1], p2[3]))
    elif p2[1] == "from":
        coords = tuple(int(i) for i in p2[0].split(","))
        addFrom(node, p2[2], coords)
#print(f"Original  : {data}")
newSimplifyData()

reduceData()
#for i in finalMap:
#    print(f"{i}:{finalMap[i]}")
print(len(data), len(finalMap))

print(finalMap['X'])