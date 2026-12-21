from collections import Counter

def solution(nums):
    poketmon = set(nums)
    target = len(nums) // 2
    
    if len(poketmon) > target:
        return target
    else: 
        return len(poketmon)
