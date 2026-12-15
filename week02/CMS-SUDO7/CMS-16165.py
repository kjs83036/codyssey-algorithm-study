import sys
input = sys.stdin.readline

n, m = map(int, input().split())
girlgroup_to_member = {}
member_to_girlgroup = {}

for i in range(n):
    team = input().strip()
    count = int(input())
    members = []                

    for i in range(count):          
        name = input().strip()
        members.append(name)
        member_to_girlgroup[name] = team   

    girlgroup_to_member[team] = sorted(members)     

for i in range(m):             
    name = input().strip()
    type = int(input())

    if type == 0:                  
        for member in girlgroup_to_member[name]:        
            print(member)
    else:                         
        print(member_to_girlgroup[name])                
