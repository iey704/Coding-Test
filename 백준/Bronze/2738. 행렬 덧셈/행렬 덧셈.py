import sys
input = sys.stdin.readline


def main():
    n, m = map(int, input().split())

    maps_a = []
    maps_b = []

    for _ in range(n):
        maps_a.append(list(map(int, input().split())))

    for _ in range(n):
        maps_b.append(list(map(int, input().split())))

    for i in range(n):
        answer = [] # 매행마다 만들고 출력
        for j in range(m):
            answer.append(maps_a[i][j]+maps_b[i][j])
        print(*answer)

main()
