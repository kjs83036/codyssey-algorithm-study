import sys

"""
py 파일명.py < data.txt 로 실행하기
"""
input = sys.stdin.readline

n = int(input())

# 튜플을 쓴 이유: 관례, 원본 보존, 튜플이 list보다 조금 더 작음.
l = [tuple(map(int, input().split())) for _ in range(n)]

"""
정렬을 직접 구현하라는 조건이 없고,
1초라는 제약조건이 있어서 내장함수 sorted를 씀
"""
for x, y in sorted(l):
    print(x, y)