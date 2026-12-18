def solution(progresses, speeds):
    work = []
    # 남은 작업 일수 계산
    for p,s in zip(progresses, speeds):
        remain = 100-p
        if remain % s == 0: work.append(remain // s)
        else: work.append(remain // s + 1)
    
    answer = []
    standard = work[0]
    count = 1
    
    for w in work[1:]:
        if w <= standard: 
            count += 1
        else:
            answer.append(count)
            standard = w
            count = 1
    answer.append(count)
    
    return answer