import sys
input = sys.stdin.readline

n = input().rstrip("\n")
first_set = set(map(int, input().rstrip("\n").split(" ")))
n = input().rstrip("\n")
second_list = list(map(int, input().rstrip("\n").split(" ")))

for l in second_list:
    if l in first_set:
        print(1)
    else:
        print(0)
