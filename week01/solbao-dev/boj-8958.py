t = int(input())  # 테스트 케이스 개수

for _ in range(t):
    s = input()
    total = 0   # 이 문자열의 총점
    streak = 0  # 지금까지 연속으로 나온 O의 개수

    for ch in s:
        if ch == 'O':
            streak += 1      # 연속 O가 하나 늘어남
            total += streak  # 이번 O의 점수 = 현재 연속 개수
        else:
            streak = 0       # X를 만나면 연속이 끊김

    print(total)
