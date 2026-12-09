"""2번 문제"""

test_num = int(input())
test = ""
answer = ""
count = 0
result = 0

print("진행할 테스트 회수 : "+str(test_num))

for i in range(test_num):
    print("테스트 케이스 입력을 "+str(test_num)+"만큼 반복합니다")
    print(str(i+1)+"번째 입력 : 80개 안쪽으로 테스트할 답을 입력하세요. OX로 입력하세요")
    test = input()
    print("길이 : "+str(len(test)))

    for word in test:
        answer = str(word).upper()
        print(answer)
        if answer =="O":
            count += 1
            result += count
            print(result)
        else:
            count = 0
            print(result)

    print(str(i+1)+"번째 점수 : "+str(result))
    count = 0
    result = 0

        


