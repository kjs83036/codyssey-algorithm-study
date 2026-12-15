# 14425 # https://acmicpc.net/problem/14425 # 문자열 집합

# 첫 줄 : N M

# 1<= N <= 10,000
# 1<= M <= 10,000

# 문자열은 집합 S라고 함
# 둘쨰줄 부터는 문자열들이 주어진다.

# 입력은 알파벳 소문자 , length < 500
# 집합 S에 같은 문자열이 여러 번 주어지는 경우 X

# 문제를 이해하기 힘들었으나
# 5 11 의 경우
# 처음 5줄은 집합 S에 포함되는 문자열이다.
# 다음 11줄은 검사가 필요한 문자열이다.

# 예제를 조사해 본 결과 N M(첫쨰줄)을 제외한 줄의 수가 N + M 과 같다.

# 위의 N개의 줄의 문자열들은 세트에 포함시키고
# 다음 M개는 줄 마다 해당 세트내의 문자열만 포함되있는지만 확인하면 된다.

# from string import ascii_lowercase
import sys
first_line = input().strip()
first_line_split = first_line.split()
if len(first_line_split) !=2:
    print("입력이 예상과 다릅니다.")
    sys.exit()

# print("first_line_split = " , first_line_split)
n,m = [int(a) for a in first_line_split]

# print(" n , m = ", n , m)
# print(" type of n ,type of  m = ", type(n) , type(m))

# set_a = {} 시 오류 발생함
set_a = set()

# N개의 입력
for i in range(n):
    str_n = input().strip()
    # uppack_str_n = {s for s in str_n}
    set_a.add(str_n)

    # print(f"{n}줄 중 {i}줄")
    # print(f"set_a = {set_a}")
    # print(f"str_n = {str_n}")
# print("n줄 입력 후 등록된 문자열")
# print(set_a)

result = 0
flag = False

# M개의 입력
for S in range(m):      # S = 0, 1, 2, 3, ... , M
    str_m = input().strip()

    # 줄 안에서 확인
    if str_m in set_a:
        flag = True

    # 해당 set_a에 포함된 문자열이면
    if flag == True:
        result += 1
    # 초기화
    flag =False

    # if str_m in set_a:
    #     result+=1
    
print(result)

