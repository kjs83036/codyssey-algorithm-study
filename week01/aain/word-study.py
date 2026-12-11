s = input().upper()

abcs = [ chr(x) for x in range(65, 91) ]
# print(abcs)
r = []

for abc in abcs:
    # print(abc, ":", s.count(abc))
    r.append(s.count(abc))

max_count = max(r)
if r.count(max_count) > 1:
    print("?")
else:
    print(chr(r.index(max_count) + 65))
