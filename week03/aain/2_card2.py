n = int(input())
numbers = [x for x in range(1, n+1)]

for i in range(len(numbers) -1):
    numbers.pop(0)
    # number = numbers.pop(0)
    numbers = numbers[1:] + [numbers[0]]
    # numbers.append(number)

print(numbers[0])   

# `9`를 입력했을 때 예시
# 123456789
# 34567892
# 5678924
# 789246
# 92468
# 4682
# 826
# 62
# 2