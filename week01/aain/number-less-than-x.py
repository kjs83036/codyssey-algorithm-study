n, x = map(int, input().split())

a = list(map(int, input().split()))

r = ""

for aa in a:
    if aa < x:
        r = r + str(aa) + " "

print(r)