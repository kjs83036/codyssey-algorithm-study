import sys

books = sys.stdin.readlines()[1:]

bestsellers = []  # for문 안에서 현재 시점의 가장 많이 팔린 책
d, max_number = 0, 0  # for문 안에서 현재 시점의 가장 많이 팔린 책종

# 중복 제거
titles = list(set(books))
counts = []

for title in titles:
    # 권수 파악
    c = books.count(title)

    if max_number == c:
        d += 1
        bestsellers.append(title)
    
    if max_number < c:
        max_number = c
        d = 0
        bestsellers = [title]

# 사전순으로 정렬 후 한권만 출력
print(sorted(bestsellers)[0])