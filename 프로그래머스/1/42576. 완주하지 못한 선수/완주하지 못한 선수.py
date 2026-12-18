def solution(participant, completion):
    count = {}
    for person in participant:
        count[person] = count.get(person,0) + 1
    for person in completion:
        count[person] -= 1
    for k, v in count.items():
        if v == 1: return k