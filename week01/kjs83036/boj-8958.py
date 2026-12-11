import sys

input = sys.stdin.readline

len_test = int(input())
str_list = []
for i in range(len_test):
    str_list.append(input().rstrip("\n"))

result = []
for i in range(len(str_list)):
    result_line = 0
    score = 1
    before_o = False
    for str_one in str_list[i]:
        if str_one == "O":
            result_line += score
            before_o = True
            if before_o:
                score += 1
        else:
            score = 1
            before_o = False
    result.append(result_line)

for i in range(len(result)):
    print(result[i])
