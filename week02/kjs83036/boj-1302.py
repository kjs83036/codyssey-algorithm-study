import sys

input = sys.stdin.readline
n = int(input().rstrip("\n"))
dict_word = {}
for i in range(n):
    word = input().rstrip("\n")
    if word in dict_word:
        dict_word[word] += 1
    else:
        dict_word[word] = 1

max_count = max(dict_word.values())
result = []
for k, v in dict_word.items():
    if v == max_count:
        result.append(k)
if len(result) > 1:
    result = sorted(result)
print(result[0])
