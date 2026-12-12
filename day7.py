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

def checkRelInData(item, rel):
    op = item[0]
    for r1 in rel:
        if r1[0] == op:
            if op == FROM:
                if item[1] == r1[1] and item[2] == r1[2]:
                    return True
            elif op == BETWEEN:
                if (item[1][0] == r1[1][0] and item[1][1] == r1[1][1]) or (item[1][0] == r1[1][1] and item[1][1] == r1[1][0]):
                    return True
    return False

def replaceAwithB(a, b):
    relA = data[a]
    relB = data[b]
    relB.update(relA)
    toRemove = [x for x in relB if x[0] == FROM and x[1] in (a, b)]
    for v in toRemove:
        relB.remove(v)
    data.pop(a)
    for item in data:
        replaced = False
        newFullRel = set()
        for rel in data[item]:
            if a in rel or (rel[0] == BETWEEN and a in rel[1]):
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

def simplifyData():
    while True:
        replaced = False
        for item in data:
            listRel = list(data[item])
            if len(listRel) == 2 and all(rel[0] == FROM for rel in listRel):
                #print(f"Found two FROM relations for {item}: {listRel}")
                rel1 = listRel[0]
                rel2 = listRel[1]
                a = rel1[1]
                b = rel2[1]
                newDist = (rel2[2][0] - rel1[2][0], rel2[2][1] - rel1[2][1])
                for v in data[a]:
                    if v[0] == FROM and v[1] == item:
                        data[a].remove(v)
                        break
                for v in data[b]:
                    if v[0] == FROM and v[1] == item:
                        data[b].remove(v)
                        break
                data[a].add((FROM, b, newDist))
                data[b].add((FROM, a, (-newDist[0], -newDist[1])))
                data.pop(item)
                replaced = True
                break
            zeroDistRels = [rel for rel in listRel if rel[0] == FROM and rel[2] == (0, 0)]
            if len(zeroDistRels) > 0:
                rel = zeroDistRels[0]
                #print(f"Found FROM with zero distance for {item}: {rel}")
                replaceAwithB(item, rel[1])
                replaced = True
                break
            betweens = [a for a in data[item] if a[0] == BETWEEN]
            if len(betweens) > 1:
                for i in range(len(betweens) - 1):
                    rel1 = betweens[i]
                    for j in range(i+1, len(betweens)):
                        rel2 = betweens[j]
                        link = rel1[1][0] if rel1[1][0] in rel2[1] else (rel1[1][1] if rel1[1][1] in rel2[1] else None)
                        if link is not None:
                            print(f"Found linked between in {item}: {rel1} {rel2}")
                            otherElements = [a for a in rel1[1] if a != link] + [a for a in rel2[1] if a != link]
                            replaceAwithB(otherElements[0], otherElements[1])
                            replaced = True
                            break
            for i in range(len(listRel) - 1):
                rel1 = listRel[i]
                for j in range(i+1, len(listRel)):
                    rel2 = listRel[j]
                    op = rel1[0]
                    if rel2[0] == op:
                        if op in (FROM, RELATIVE) and rel1[2] == rel2[2]:
                            print(f"Found duplicate {op} in {item}: {rel1}, {rel2}")
                            data[item].remove(rel1)
                            replaceAwithB(rel1[1], rel2[1])
                            replaced = True
                            break
                if replaced:
                    break
            if replaced:
                break
        if not replaced:
            break




finalMap = {}

def reduceData():
    while True:
        reduced = False
        for item in data:
            for rel in data[item]:
                op = rel[0]
                if op == AT:
                    finalMap[item] = rel[1]
                    data.pop(item)
                    reduced = True
                    break
                elif op == BETWEEN:
                    a = rel[1][0]
                    b = rel[1][1]
                    if a in finalMap and b in finalMap:
                        ac = finalMap[a]
                        bc = finalMap[b]
                        finalMap[item] = ((ac[0] + bc[0]) // 2, (ac[1] + bc[1]) // 2)
                        data.pop(item)
                        reduced = True
                        break
                elif op == FROM:
                    fromItem = rel[1]
                    dist = rel[2]
                    if fromItem in finalMap:
                        fc = finalMap[fromItem]
                        finalMap[item] = (fc[0] + dist[0], fc[1] + dist[1])
                        data.pop(item)
                        reduced = True
                        break
                elif op == RELATIVE:
                    a = rel[1]
                    b = rel[2]
                    if a in finalMap and b in finalMap:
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

def findCoords(item):
    if item not in data:
        return None
    print(item, data[item])
    if data[item][0] == AT:
        return data[item][1]
    elif data[item][0] == BETWEEN:
        c1 = findCoords(data[item][1][0])
        c2 = findCoords(data[item][1][1])
        if c1 is None or c2 is None:
            return None
        return ((c1[0] + c2[0]) // 2, (c1[1] + c2[1]) // 2)
    elif data[item][0] == FROM:
        c = findCoords(data[item][2])
        if c is None:
            return None
        return (c[0] + data[item][1][0], c[1] + data[item][1][1])

def lookForLinkedBetweens():
    for item in data:
        relList = list(data[item])
        for i in range(len(relList) - 1):
            rel1 = relList[i]
            for j in range(i+1, len(relList)):
                rel2 = relList[j]
                if (rel1[0] == BETWEEN and rel2[0] == RELATIVE and rel2[1] in rel1[1]) or (rel1[0] == RELATIVE and rel2[0] == BETWEEN and rel1[1] in rel2[1]):
                    print(f"Found linked between in {item}: {rel1} {rel2}")

def printFroms(elem, offset=0, previous = None):
    if elem not in data:
        return
    froms = [a for a in data[elem] if a[0] == FROM]
    for f in froms:
        if f[1] == previous:
            continue
        print(f"{' ' * offset}{elem} is FROM {f[1]} at {f[2]} ")
        printFroms(f[1], offset = offset+2, previous=elem)

def lookForMultiBetweens():
    for item in data:
        bw = [a for a in data[item] if a[0] == BETWEEN]
        if len(bw) > 1:
            elems = {a for rel in bw for a in rel[1]}
            print(item, data[item])
            for elem in elems:
                print(f"  {elem}: {data[elem] if elem in data else None}, {finalMap[elem] if elem in finalMap else None}")
                printFroms(elem, 4)

def lookForTrapezoids():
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
                    print(f"Found trapezoid: {item} is BETWEEN {a} and {b}, {mid2} is between {a2} and {b2}")
                    dist = (-(fra[0][2][0] + frb[0][2][0]) // 2, -(fra[0][2][1] + frb[0][2][1]) // 2)
                    addFrom(item, mid2, dist)
                    if mid2 in finalMap:
                        print(f"  !! Midpoint {mid2} has coordinates {finalMap[mid2]} !!")

#print(f"Original  : {data}")
simplifyData()
#print(f"Simplified: {data}")
lookForTrapezoids()
reduceData()
print(len(data), len(finalMap))

print(finalMap['X'])