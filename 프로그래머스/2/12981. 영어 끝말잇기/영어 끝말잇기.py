def solution(n, words):
    seen = [] # 중복 허용 X
    turn = 0
    for i in range(len(words)):
        if i == 0: 
            seen.append(words[i])
            continue
        else:   
            if words[i-1][-1] == words[i][0]: # 단어가 이어진다면
                seen.append(words[i])
                if len(set(seen)) != len(seen): 
                    person = i % n + 1
                    turn = i // n + 1
                    return [person, turn] 
            else:
                person = i % n + 1 # 번호
                turn = i // n + 1 # 차례
                return [person, turn]
        turn += 1
    return [0,0]