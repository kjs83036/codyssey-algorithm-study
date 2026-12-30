"""
100만개의 문자를 가지는 문자열을 for문과 count()로 접근했을 때의 각각 소요시간 측정 코드
"""

import random, string, timeit

s = "".join(random.choices(string.ascii_uppercase, k=1_000_000))

def python_loop():
    counts = {c: 0 for c in string.ascii_uppercase}
    for c in s:
        counts[c] += 1
    return counts

def builtin_count():
    return {c: s.count(c) for c in string.ascii_uppercase}

print(timeit.timeit(python_loop, number=10))
print(timeit.timeit(builtin_count, number=10))