import collections
from functools import reduce
from operator import mul

import aoc

data = aoc.readFileAsListOfIntegers("day1")
data = collections.Counter(data)
data = [x[0] for x in sorted(data.items(), key=lambda x: x[1])]
part1 = reduce(mul, data[-3:])
print(part1)
part2 = reduce(mul, data[:3])
print(part2)
