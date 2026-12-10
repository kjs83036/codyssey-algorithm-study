# https://acmicpc.net/problem/10871     # X보다 작은 수

# 첫번째줄 :  정수의 개수 N(1 <=N <=100)
# 둘쨰 줄 : v정수가 공백으로 구분됨
# 셋째 줄 : V
# 둘째 줄과 셋째 줄 v,V(-100 <= v <= 100)
#
# 첫째줄 N개 중에 v가 총 몇개인지 찾아야한다.


n = int(input())

line2 = input()
line2 = [int(number) for number in line2.split()]           # O(?) --(AI)--> O(N)

line3 = int(input())

# if n == 0 or len(line2) == 0 or line3 ==0:

i = 0

for v in line2:             #O(N)
    if line3 == v:          #O(1)
        i +=1
                            #O(N)
print(i)