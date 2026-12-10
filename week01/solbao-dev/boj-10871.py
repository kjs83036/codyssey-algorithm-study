n, x = map(int, input().split())    # 수열 길이 N, 기준값 X
numbers = map(int, input().split()) # 수열 A

result = []
for number in numbers:
    if number < x:          # X보다 작은 수만
        result.append(number)  # 입력 순서 그대로 담는다

print(*result)  # 공백으로 구분해 한 줄에 출력
