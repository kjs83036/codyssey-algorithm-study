import sys

books = sys.stdin.readlines()[1:]
bestsellers = {} 

for book in books:
    book = book.strip()
    bestsellers[book] = bestsellers.get(book, 0) + 1
        
max_value = max(bestsellers.values())
result = [key for key, value in bestsellers.items() if value == max_value]

print(min(result))