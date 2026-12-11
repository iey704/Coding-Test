def solution(answers):
    answer = [0, 0, 0]
    patterns = [
        [1, 2, 3, 4, 5],
        [2, 1, 2, 3, 2, 4, 2, 5],
        [3, 3, 1, 1, 2, 2, 4, 4, 5, 5],
    ]
    p1 = patterns[0]
    p2 = patterns[1]
    p3 = patterns[2]

    for i in range(len(answers)):
        if p1[i % len(p1)] == answers[i]:
            answer[0] += 1
        if p2[i % len(p2)] == answers[i]:
            answer[1] += 1
        if p3[i % len(p3)] == answers[i]:
            answer[2] += 1

    max_val = max(answer)
    result = []

    for i in range(len(answer)):
        if answer[i] == max_val:
            result.append(i + 1)

    return result