import sys
input = sys.stdin.readline

n, m = map(int, input().split())

strings = set()

for i in range(n):
    word = input().strip()
    strings.add(word)

count = 0

for i in range(m):
    word = input().strip()
    if word in strings:           
        count += 1       

print(count)