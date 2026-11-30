def solution(code):
    a=0
    ret=""
    for i in range(len(code)):
        if code[i]=="1":
            a=1-a
        elif a==0 and i%2==0:
            ret+=code[i]
        elif a==1 and i%2==1:
            ret+=code[i]
    if ret=="":
        return "EMPTY"
    return ret