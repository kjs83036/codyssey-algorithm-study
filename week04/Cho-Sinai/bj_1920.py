N = int(input())
A = list(map(int, input().split()))
M = int(input())
B = list(map(int, input().split()))

A.sort()


for i in B:
    left = 0
    right = len(A) - 1

    while left <= right:
        mid = (left+right) // 2

        if i == A[mid]:
            print(1)
            break

        elif i < A[mid]:
            right = mid - 1

        else:
            left = mid + 1

    if left > right:
        print(0)


