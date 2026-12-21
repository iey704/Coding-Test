from collections import Counter

def solution(nums):
    poketmon = set(nums)
    cnt = Counter(poketmon)
    target = len(nums) // 2
    
    if len(cnt) > target:
        return target
    else: 
        return len(cnt)
