from math import sqrt

def checkPronic(X):
    a = sqrt(X)
    a = int(a)
    if(a * (a+1) == X):
        bool='Yes'
    else:
        bool='No'

    return bool


n = int(input())
print(checkPronic(n))