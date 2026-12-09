"""선택문재 : 단어 공부"""
""" 영어 단어를 입력받은 후 해당 단어에서 가장 많이 사용된 알파벳을 출력한다.
단, 동일한 사용횟수를 가진 알파벳이 있다면 값으로 물음표를 반환한다."""


from collections import Counter

count = 0
text = ""
"""text : 입력받은 영어 단어 변수"""

print("영어 단어를 입력해주세요")
text = input()
text.upper()

"""문자열에서 글자별 빈도수를 계산하여 딕셔너리 형태로 반환하는 함수"""
result = Counter(text)
print("빈도수 결과 : "+str(result))

"""글자별 빈도수 중 최대값을 갖는 글자의 빈도수를 반환하는 함수"""
max_result=max(result.values())
print("최대 빈도수 : "+str(max_result))

"""최대 빈도수를 갖는 글자가 여러개일 경우 물음표를 반환하고, 최대 빈도수가 1개일 경우 최대 빈도수를 갖는 글자를 반환"""
for key, value in result.items():
    if value == max_result:
        count += 1    
        final_result = key    
        
if count > 1:
    final_result = "?"

print(final_result)    
