import sys
input = sys.stdin.readline
from collections import deque

n = int(input())
queue = deque(range(1, n + 1))

while len(queue) > 1:
    queue.popleft()     
    card = queue.popleft() 
    queue.append(card)    

print(queue[0])
