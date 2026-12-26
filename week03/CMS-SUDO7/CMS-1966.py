import sys
input = sys.stdin.readline
from collections import deque

t = int(input())

for _ in range(t):
    n, m = map(int, input().split())
    ranking = list(map(int, input().split()))
    queue = deque(enumerate(ranking))
    count = 0
    while queue:
        idx, p = queue.popleft()
        if any(p < other_p for _, other_p in queue):
            queue.append((idx, p))
        else:
            count += 1
            if idx == m:
                print(count)
                break