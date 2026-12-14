
import sys
book_dict = {}

for i in range(5):
    # k v 를 입력하시요.
    input_line = input("k v 를 입력하시요. >").split()
    if len(input_line) != 2:
        sys.exit()
    input_k , input_v = input_line
    book_dict[input_k] = input_v

    book_dict = dict(sorted(book_dict.items()))
    print(book_dict)
