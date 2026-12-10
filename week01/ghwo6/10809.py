# https://acmicpc.net/problem/10809             # 알파벳 찾기

# 알파벳 소문자로만 이루어진 단어 S

# 첫째 줄 단어 S : 길이를 100을 넘지않음 : len(S) < 100

# 출력 : 각 각의 알파벳에 대하여 a,b,c,d,e,, ... ,z가 처음 등장하는 위치를 공백으로 구분하여 출력함
# baekjoon
line1 = input()

# 코딩 오류 aMap = {alphabhet:0 for alphabhet in ord(range(97,122+1))}

# 코딩 오류 aMap = {alphabhet:0 for alphabhet in [str(i) for i in range(97,122+1)]}


result = []
aMap = {alphabhet:None for alphabhet in [chr(i) for i in range(97,122+1)]}


# print(aMap)

for index,ch in enumerate(line1):

    if aMap[ch] != None:

        pass

    else:
        aMap[ch] = index


# for k,v in enumerate(aMap):
#     if v == None:
#         aMap[k] = -1

for k in aMap.keys():
    if aMap[k] == None:
        aMap[k] = -1
# print(aMap)

# for k,v in enumerate(aMap):
#     result.append(v)

# print(aMap.keys())

for k in aMap.keys():
    result.append(aMap[k])

result = map(str,result)

print(" ".join(result))

