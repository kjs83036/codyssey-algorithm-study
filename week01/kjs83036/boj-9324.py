import sys
import copy
input = sys.stdin.readline

test_count = int(input())
str_list = []
for i in range(test_count):
    str_list.append(input().rstrip("\n"))
result = []

for i in range(test_count):
    next_word=""
    skip=False
    # 이거 너무 적기 힘든데 문자열을 숫자로 변환해서 for문으로 문자 ->숫자-> 문자로 생성할수도 있지 않을까요?
    dict_alpha = {
    "A" : 0,
    "B" : 0,
    "C" : 0,
    "D" : 0,
    "E" : 0,
    "F" : 0,
    "G" : 0,
    "H" : 0,
    "I" : 0,
    "J" : 0,
    "K" : 0,
    "L" : 0,
    "M" : 0,
    "N" : 0,
    "O" : 0,
    "P" : 0,
    "Q" : 0,
    "R" : 0,
    "S" : 0,
    "T" : 0,
    "U" : 0,
    "V" : 0,
    "W" : 0,
    "X" : 0,
    "Y" : 0,
    "Z" : 0
}
    for j, str_one in enumerate(str_list[i]):
        if skip:
            #print(j, len(str_list[i]))
            skip=False

            if j == len(str_list[i])- 1:
    	        result.append("OK")
            continue
        dict_alpha[str_one]+=1
        #print(j, len(str_list[i]))
        if dict_alpha[str_one] ==3:
            next_word = str_one
            dict_alpha[str_one] = 0
            if (len(str_list[i])-1) <=j:
                result.append("FAKE")
                #print("fake1")
                break
            if next_word != str_list[i][j+1]:
                result.append("FAKE")
                #print("fake2")
                break
            next_word=""
            skip=True
        
        if j == len(str_list[i])- 1:
    	    result.append("OK")
for r in result:
    print(r)