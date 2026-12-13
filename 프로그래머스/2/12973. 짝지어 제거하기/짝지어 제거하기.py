def solution(s):
    answer = []

    for c in s:
        if answer and answer[-1] == c: 
            answer.pop()
        else:
            answer.append(c)
            
    if len(answer) == 0:
        return 1
    else:
        return 0