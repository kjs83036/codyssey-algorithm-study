number = int(input())
order = ""
numbers = []

for i in range(number):
    order = input().split()
    if order[0] == "push":
        num = int(order[1])
        numbers.append(num)
    
    elif order[0] == "top":
        if len(numbers) > 0:
            print(numbers[-1])
        else:
            print(-1)

    elif order[0] == "size":
        print(len(numbers))

    elif order[0] == "empty":
        if len(numbers) == 0:
            print(1)
        else:
            print(0)
    
    elif order[0] == "pop":
        if len(numbers) == 0:
            print(-1)
        else: 
            result = numbers[-1]
            print(result)
            numbers.pop()
            #print(numbers.pop())


        

    

    
