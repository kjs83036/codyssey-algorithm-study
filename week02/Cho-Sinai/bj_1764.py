numbers = input().split()
N_ear = int(numbers[0])
M_eye = int(numbers[1])

name = ""
N_set = set()
M_set = set()
#M_list = []


def never_known(num1, num2):
    for i in range(num1):
        name = input().strip().lower()[:20]
        N_set.add(name)

#    for i in range(num2):
#        name = input().strip().lower()[:20]
#        M_list.append(name)

#    del M_list[:1]
#    M_set = set(M_list)

    for i in range(num2):
        name = input().strip().lower()[:20]
        M_set.add(name)

    result = N_set.intersection(M_set)

    print(len(result))
    
    for name in sorted(result):
        print(name)


if 1 <= N_ear < 500001 and 1 <= M_eye < 500001:
    never_known(N_ear, M_eye)