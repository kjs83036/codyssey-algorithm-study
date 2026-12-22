# https://acmicpc.net/problem/2164 # 카드2

# 첫째 줄 : N : 1 <= N <= 500,000
from collections import deque


first_line = n = int(input().strip())

def sort_function(d : deque):
    # print(id(d))
    d.pop()
    d.appendleft(d.pop())

deck :deque = deque()

# 덱을 만듭니다.

# print(id(deck))

for i in range(1,n+1):
    deck.appendleft(int(i))

while deck.__len__() != 1:
    sort_function(deck)

if deck.__len__() == 1:
    print(deck.pop())

# print(id(deck))