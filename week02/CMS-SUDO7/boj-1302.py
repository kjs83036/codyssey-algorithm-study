n = int(input())
books = {}

for i in range(n):  
    title = input().strip()
    if title in books:
        books[title] += 1
    else:
        books[title] = 1

maxcount = max(books.values())

bestbooks = []

for title in books:
    if books[title] == maxcount:
        bestbooks.append(title)

print(min(bestbooks))
