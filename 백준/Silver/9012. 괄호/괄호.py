import sys
input = sys.stdin.readline

def check(str):
    stack = []
    for i in range(len(str)):
        if str[i] == '(':
            stack.append(str[i])
        elif str[i] == ')':
            if not stack: return 'NO' # 빈 스택인 경우 종료
            stack.pop()
    
    if len(stack) == 0: return 'YES'
    else: return 'NO'

def main():
    n = int(input())
    for _ in range(n):
        answer = check(input().rstrip("\n"))
        print(answer)

main()