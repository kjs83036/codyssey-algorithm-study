# https://acmicpc.net/problem/11650 # 좌표 정렬하기

# 첫쨰줄 : 줄의 갯수 : N : 1 <= N <= 100,000

# 이후 줄: x y : -100,000 <= x, y <= 100,000

import random
from sys import stdin,stdout

# stdin = open("week04/ghwo6/11650_test_input.txt", "r")

first_line = int(stdin.readline().strip())

# stdout.write(f"{first_line}\n")
# stdout.flush()

lines :list[int] = []

for _ in range(first_line):
    line:tuple[int] =  tuple(map(int,stdin.readline().strip().split(" ")))
    # stdout.write(f"{line}\n")
    # stdout.flush()
    lines.append(line)
# 버블 소트 # 백준에서 속도 문제로 탈락
# for i in range(first_line-1):
#     for j in range(first_line-1-i):
#         if lines[j][0] > lines[j+1][0]:
#             lines[j+1] , lines[j] = lines[j],lines[j+1]
#         elif lines[j][0] == lines[j+1][0]:
#             if lines[j][1] > lines[j+1][1]:
#                 lines[j+1] , lines[j] = lines[j],lines[j+1]



for i in range(first_line):
    print(f"{lines[i][0]} {lines[i][-1]}")