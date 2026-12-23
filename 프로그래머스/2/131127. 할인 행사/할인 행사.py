from collections import Counter

def solution(want, number, discount):
    answer = 0
    cnt = Counter(discount)
    target = Counter(dict(zip(want, number)))

    # 원하는 제품을 모두 살 수 있는지 체크
    for i in range(len(want)):
        if cnt[want[i]] == 0:
            return 0
        if cnt[want[i]] < number[i]:
            return 0
        
    # 원하는 제품을 언제 다 살 수 있는지 체크
    for j in range(len(discount)):
        if len(discount[j:j+10]) < 10:
            continue
        else:
            if target == Counter(discount[j:j+10]): 
                answer += 1
            else: 
                continue
    
    return answer