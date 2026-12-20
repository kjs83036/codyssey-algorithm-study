import sys
input = sys.stdin.readline

from collections import deque
test_count = int(input().rstrip("\n"))

for _ in range(test_count):
    string_funtion = input().rstrip("\n")
    string_funtion = string_funtion.replace("RR", "")
    len_array = int(input().rstrip("\n"))
    array = input()[1:-2].split(",")
    if array !=[""]:
        array = list(array)
    else:
        array = []
        
    array_deq = deque(array)
    check = False
    for s in string_funtion:
        if s =="R":
            array_deq.reverse()
        else:
            if len(array_deq) != 0:
                array_deq.popleft()
            else:
                check = True
                break
    array = list(array_deq)
    result = "["+",".join(array)+"]"
    if check == False:
        print(result)
    else:
        print("error")
