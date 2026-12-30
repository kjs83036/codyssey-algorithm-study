# https://acmicpc.net/problem/1920 # 수 찾기

# 정수 X가 존재하는지 확인 하는 프로그램

# 첫번째 줄 : 입력의 수 : N : 1 <= N <= 100,000

# 이후 줄 : 숫자 : M : 1 <= M <= 100,000

from sys import stdin,stdout

stdin = open("week04/ghwo6/1920_test_input.txt","r")

first_line = stdin.readline().strip()

lines :list[int]= []

for i in range(first_line):
    