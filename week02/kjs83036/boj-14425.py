import sys

input = sys.stdin.readline
n, m = map(int, input().split())
str_n_set = set()
str_m_list = []
count = 0
for i in range(n):
    str_n_set.add(input().rstrip("\n"))
for j in range(m):
    str_m_list.append(input().rstrip("\n"))

for s in str_m_list:
    if s in str_n_set:
        count += 1
print(count)
