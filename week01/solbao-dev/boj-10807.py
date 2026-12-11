n = int(input())                          # 정수 개수 N
numbers = list(map(int, input().split())) # N개의 정수
v = int(input())                          # 찾을 값 v

count = 0
for number in numbers:
    if number == v:   # v와 같은 값이면
        count += 1    # 개수를 1 늘린다

print(count)
