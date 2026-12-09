""""1번 문제"""

import random

answer = []

def more_small(number_1,number_2): 

    num_list = random.sample(range(1,20),number_1)
    """sample() 은 중복되지 않는 임의의 값을 뽑는 함수"""
    """random() 은 무작위로 값을 뽑아내는 함수"""
    """ 이 함수는 1~20 사이의 숫자를 number_1개 만큼 겹침없도록 무작위로 뽑아내고, 
     그 결과를 리스트로 반환한다. 그 후 리스트를 출력할 때 쉼표가 아닌 공백으로 값을 구분짓도록 
     하는 함수이다 """
    print(num_list)

    for num in num_list:
        if num < number_2:
            """print(num)"""
            answer.append(num)

    print(" ".join(map(str, answer)))
            

if __name__ == "__main__":
    more_small(10, 7)


""" 2번 문제 """

