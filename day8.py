lines = [l.strip() for l in open("resources/day8_test_input.txt", "r").readlines()]
seed = lines[0].split(' ')[1]
pwStart = int(lines[1].split(' ')[2])
pwLength = int(lines[2].split(' ')[2])

seed = '123456'
pwStart = 10000

pwstr = seed
n = 1
while len(pwstr) < pwStart+pwLength-1:
    substr = pwstr[n-1:n-1+n]
    substr = substr[::-1]
    pwstr += substr
    n += 1

print(pwstr)
prev = 0
for i in range(len(pwstr)):
    if pwstr[i] == '1':
        print(i, i-prev)
        prev = i

pw = pwstr[pwStart-1:pwStart-1+pwLength]
print(pw)

