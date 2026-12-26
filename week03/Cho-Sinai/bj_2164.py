from collections import deque

number = int(input())
card = deque(range(1, number + 1))

while(len(card) > 1):
    card.popleft()
    card.append(card.popleft())

print(card[0])
    


