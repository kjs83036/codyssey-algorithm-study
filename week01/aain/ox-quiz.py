
t = int(input())

for i in range(t):
    total_score, score = 0, 0
    oxs = input()
    
    for ox in oxs:
        if ox == "O":
            score += 1
            total_score += score
        else: score = 0
    
    print(total_score)
