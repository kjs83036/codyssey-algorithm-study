import sys
input = sys.stdin.readline

count = int(input().rstrip("\n"))
result = []
for _ in range(count):
    x_y_list = list(map(int, input().rstrip("\n").split(" ")))
    result.append(x_y_list)

for x_y in sorted(result):
    print(str(x_y[0])+" "+ str(x_y[1]))
