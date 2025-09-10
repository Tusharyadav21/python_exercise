def triangle(n):
    l=0
    for i in range(n):
        l=n-i-1
        print("-"*l,"*"*(n-l+i))


num=int(input())
triangle(num)