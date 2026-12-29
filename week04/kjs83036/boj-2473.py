import sys
from itertools import combinations

input = sys.stdin.readline

size = input().rstrip("\n")

number_list = map(int, input().rstrip("\n").split(" "))

comb_list = list(combinations(number_list, 3))

min = min(comb_list, key=lambda x:abs(sum(x)))
str_min = list(map(str, sorted(min)))
print(" ".join(str_min))
#print(" ".join(str(sorted(min))))
