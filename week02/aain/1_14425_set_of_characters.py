n, m = map(int, input().split())

s = set()

for i in range(n):
    s.add(input())
# print(s)

c = 0
for j in range(m):
    target = input()
    if target in s:
        c += 1

print(c)