import sys
input = sys.stdin.readline
num_start = int(input().rstrip("\n"))

from collections import deque

deque_number = deque()

for i in range(num_start,0 , -1):
    deque_number.append(i)
i=0
while(len(deque_number)!=0):
    tmp_number = deque_number.pop()
    if i % 2 != 0:
        deque_number.appendleft(tmp_number)
    i+=1
print(tmp_number)
