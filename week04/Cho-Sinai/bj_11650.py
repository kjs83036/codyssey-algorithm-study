num = int(input())
coordinate_l = []

for i in range(num):
    x, y = map(int, input().split())
    coordinate_l.append([x, y])


result = sorted(coordinate_l, key=lambda x:(x[0], x[1]))

for i in result:
    print(i[0], i[1])
