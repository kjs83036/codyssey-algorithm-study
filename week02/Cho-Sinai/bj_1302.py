from collections import Counter

# 하루동안 팔린 책 수량
number = int(input())

def best_book(number):
# 판매된 책 목록
    sold_books = []

    for num in range(number):
        book = input().strip().lower()[:50]
        sold_books.append(book)

# 판매된 책 제목별로 빈도수 계산
    cnt_books = Counter(sold_books)
    best_book_num = int(max(cnt_books.values()))
    best_book_name = set()

    for key, value in cnt_books.items():
        if int(value) == best_book_num:
            best_book_name.add(key)

    print(sorted(best_book_name)[0])

if number <= 1000:
    best_book(number)






