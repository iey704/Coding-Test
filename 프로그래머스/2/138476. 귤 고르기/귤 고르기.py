from collections import Counter

def solution(k, tangerine):
    answer = 0
    cnt = Counter(tangerine)
    total = 0
    
    # 개수가 많은 "크기"를 가진 귤을 우선적으로 판매해야 서로 다른 종류가 최소가 된다.
    for value in sorted(cnt.values(), reverse=True):
        total += value
        answer += 1
        if total >= k: return answer