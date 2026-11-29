def solution(n):
    a=0
    b=0
    while a<n:
        b+=1
        if b%3!=0 and "3" not in str(b):
            a+=1
    return b