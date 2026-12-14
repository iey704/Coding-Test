import sys
input = sys.stdin.readline
from collections import deque

n = int(input())
queue = deque()

for _ in range(n):
    method = input().split()
    func = method[0]

    if func == 'push':
        queue.append(method[1])
    elif func == 'pop': 
        if queue: 
            number = queue.popleft()
            print(number)
        else: print(-1)
    elif func == 'size':
        print(len(queue))
    elif func == 'empty':
        if queue: print(0)
        else: print(1)
    elif func == 'front':
        if queue: print(queue[0])
        else: print(-1)
    elif func == 'back':
        if queue: print(queue[-1])
        else: print(-1)