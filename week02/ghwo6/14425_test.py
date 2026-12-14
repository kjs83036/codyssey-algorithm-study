set_a = {}

print(set_a)

set_a = {"1","2"}

print(set_a)

set_a = {"1","2","1"}

print(set_a)

print("printp")

str_b = "printp"
set_b = {a for a in str_b}

print(set_b)

# update test
set_c = {"a","b","c"}

str_c = "abcde"

print()
set_c.update([c for c in str_c])
print("set_c = ", set_c)