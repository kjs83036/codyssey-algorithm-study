number = int(input())
check_cost = []

for i in range(number):
    cost = int(input())
    if cost == 0:
        check_cost.pop()
    else:
        check_cost.append(cost)

print(sum(check_cost))
    