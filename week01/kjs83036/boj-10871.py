import sys

input = sys.stdin.readline

n, x = map(int, input().split())
a = list(map(int, input().split()))
result=[]
for i in a:
    if i <x:
        result.append(i)
print(" ".join(map(str, result)))