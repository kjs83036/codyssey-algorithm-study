import sys

"""
'py 파일명.py < data2.txt' 로 실행하기
"""
input = sys.stdin.readline

n = int(input())
n_numbers = list(map(int, input().split()))
n_numbers.sort()

m = int(input())
m_numbers = list(map(int, input().split()))

print(n_numbers)
print(m_numbers)
print()

# 2.5와 3.5를 반올림한 결과가 우리가 아는 것과 다름. (은행가 반올림)
print(f"=============== 파이썬의 반올림 =================\
    \n {5 / 2} -> {round(5 / 2)}\
     {6 / 2} -> {round(6 / 2)}\
     {7 / 2} -> {round(7 / 2)}\
     {8 / 2} -> {round(8 / 2)}\
    \n\
=================================================\n")

def binary_search(arr, target):
    left, right = 0, len(arr) - 1

    while left <= right:   # 시작점이 끝점보다 크면 종료, 0반환
        """
        arr의 길이가
        5일 때 -> 2
        6 -> 2
        7 -> 3
        8 -> 3

        인덱스 번호이기 때문에...

        홀수개 [1 5 3 2 7 2 5] ...  idx[3] -> '2'

        짝수개 [1 5 3 2 7 2] ...  idx[2] -> '3'
        """
        mid = (left + right) // 2

        if arr[mid] == target:   # 중앙 숫자와 같으면 1 반환
            print(f"\n== left: {left}, right: {right}")
            return 1
        elif arr[mid] < target:  # 중앙 숫자보다 크면
            left = mid + 1       # 시작점을 정중앙보다 오른쪽으로 한칸 더 간 곳으로
        else:
            right = mid - 1      # 마지막점을 정중앙보다 왼쪽으로 한칸 더 같 곳으로
    print(f"\n== left: {left}, right: {right}")
    return 0

for m_number in m_numbers:
    print(binary_search(n_numbers, m_number))