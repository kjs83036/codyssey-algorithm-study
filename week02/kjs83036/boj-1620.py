import sys

input = sys.stdin.readline

a, b = map(int, input().rstrip("\n").split())

dict_v1 = {}
dict_v2={}

for i in range(a):
    word = input().rstrip("\n")
    dict_v1[word] = str(i + 1)
dict_v2 = {v:k for k, v in dict_v1.items() }
dict_merge = dict_v1 | dict_v2
for j in range(b):
    word_or_number = input().rstrip("\n")
    print(dict_merge[word_or_number])
