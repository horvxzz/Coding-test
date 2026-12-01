def solution(score):
    a=[]
    for i in score:
        a.append(sum(i))

    b=[]
    for i in a:
        c=1
        for j in a:
            if j>i:
                c+=1
        b.append(c)

    return b