def route(x, y, triangle, memo):
    key = (x, y)
    if key in memo:
        return memo[key]
    
    if x == len(triangle) - 1: # 종료 조건 - 노드 끝까지 왔을 때
        return triangle[x][y] 
    else: # 왼쪽, 오른쪽 이동
        left = triangle[x][y] + route(x + 1, y, triangle, memo)
        right = triangle[x][y] + route(x + 1, y + 1, triangle, memo)
        
    memo[key] = max(left, right)
    return memo[key]

def solution(triangle):
    memo = {}
    answer = route(0, 0, triangle, memo)

    return answer