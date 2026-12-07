import sys
input = sys.stdin.readline

def main():
    grid = []
    answer = []
    for _ in range(9):
        row = list(map(int, input().split()))
        grid.append(row)

    max_num = 0
    for i in range(9):
        for j in range(9):
            value = grid[i][j]
            if value >= max_num:
                max_num = value
                answer.append((value, i + 1, j + 1))

    value, row, col = max(answer)
    print(value)
    print(row, col)

main()
