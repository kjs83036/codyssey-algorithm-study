import sys
input = sys.stdin.readline

n = int(input().rstrip("\n"))
tmp_stack = []
for i in range(n):
    number = int(input().rstrip("\n"))
    if number ==0:
        tmp_stack.pop()
    else:
        tmp_stack.append(number)
print(sum(tmp_stack))
