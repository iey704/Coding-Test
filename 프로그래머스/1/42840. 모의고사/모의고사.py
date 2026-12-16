def solution(answers):
    person1 = [1,2,3,4,5]
    person2 = [2,1,2,3,2,4,2,5]
    person3 = [3,3,1,1,2,2,4,4,5,5]
    people = [0,0,0]
    answer = []
    
    for i in range(len(answers)):
        if answers[i] == person1[i%len(person1)]: people[0] += 1
        if answers[i] == person2[i%len(person2)]: people[1] += 1
        if answers[i] == person3[i%len(person3)]: people[2] += 1
        
    max_score = max(people)
    for p in range(len(people)):
        if max_score == people[p]: answer.append(p+1)
    
    return answer