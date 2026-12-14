import sys

input = sys.stdin.readline

n, m = map(int, input().split())
pokemon = {}

for number in range(1, n + 1):
    name = input().rstrip("\n")
    pokemon[name] = str(number)
    pokemon[str(number)] = name

for _ in range(m):
    query = input().rstrip("\n")
    print(pokemon[query])
