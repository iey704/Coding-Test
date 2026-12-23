def solution(n, words):
    seen = set() # 중복 허용 X
    turn = 0
    for i in range(len(words)):
        person = i % n + 1 # 번호
        turn = i // n + 1 # 차례
        if i == 0: 
            seen.add(words[i])
            continue
        else:   
            if words[i-1][-1] == words[i][0]: # 단어가 이어진다면
                if words[i] in seen: 
                    return [person, turn] 
                else: seen.add(words[i]) # 중복이기에 단어 추가는 확인 다음에 한다.
            else:
                return [person, turn]
        turn += 1
    return [0,0]