# https://acmicpc.net/problem/15829 # Hashing


# r = 31
# M = 1234567891 (Prime Number)

# 첫째 줄 = 문자열의 길이
# 둘째 줄 = 해시로 바꿀 문자열
import sys
first_line = int(input())

second_line = input().strip()

if len(second_line) != first_line:
    sys.exit()
    
r = 31
M = 1234567891
h = 0
H = 0

for i in range(first_line):
    h += (ord(second_line[i])-96) * (r ** i)

H = h % M


print(H)