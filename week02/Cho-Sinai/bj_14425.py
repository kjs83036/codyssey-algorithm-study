numbers = input().split()
N = int(numbers[0])
M = int(numbers[1])

S = set()
S_m = []

count = 0

for num in range(N):
    words = str(input()).strip().lower()
    S.add(words)

for i in range(M):
    words = str(input()).strip().lower()
    S_m.append(words)    

for x in S:
    for y in S_m:
        if x == y:
            count += 1

#for x in S_m:
#    if x in S:
#        count += 1


print(count)