# https://acmicpc.net/problem/1302 # 베스트셀러

# 첫쨰 줄 : 책 N -> 0 < N <=1000
# 이후 줄 : 책 이름(name) (총 N개) -> 0 < len(name) <=50
#                                   name은 소문자로 이루어짐

first_line = int(input().strip())
n = first_line

book_dict = {}
for idx_n in range(n):
    book_name = input().strip()
    if book_name not in book_dict.keys():
        book_dict[book_name] = 1
    else:
        book_dict[book_name] += 1

book_dict = dict(sorted(book_dict.items()))

highest_value = 0
famous_book = ""

for k,v in book_dict.items():
    if v > highest_value:
        famous_book = k
        highest_value = v
print(famous_book)
