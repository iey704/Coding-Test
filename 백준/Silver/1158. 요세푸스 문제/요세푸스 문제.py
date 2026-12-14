import sys
input = sys.stdin.readline
from collections import deque

number = input().split()
n = int(number[0])
k = int(number[1])

# 큐에 숫자 채워넣기
queue = deque(range(1,n+1))
answer = []

count = 1
while queue:
    if count == k:
        num = queue.popleft()
        answer.append(str(num))
        count = 1
    else:
        num = queue.popleft()
        queue.append(num)
        count += 1

print("<" + ", ".join(answer) + ">")