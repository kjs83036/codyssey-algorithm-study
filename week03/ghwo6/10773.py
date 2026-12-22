# https://acmicpc.net/problem/10773 # 제로

# 첫쨰 줄 :  입력받을 라인의 수 : 정수 k : 1 <= k <= 100,000
# 이후 줄 : 정수 n : 0 <= n <= 1,000,000

# 만약에 0이 나오면 이전 줄 지움

from collections import deque

first_line = input().strip()
k = int(first_line)
s :int =0

stack1 = deque()

for i in range(k):
    data = int(input().strip())
    if data ==0:
        stack1.pop()
        continue
    stack1.append(data)

# print(stack1.__len__)
for data in stack1:
    s +=data
print(s)