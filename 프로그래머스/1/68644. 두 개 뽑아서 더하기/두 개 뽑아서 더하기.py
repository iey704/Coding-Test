def solution(numbers):
    stack = []
    
    for i in range(len(numbers)):
        for j in range(i+1, len(numbers)):
            x = numbers[i]
            y = numbers[j]
            stack.append(x+y)
                        
    answer = list(sorted(set(stack)))     
    return answer