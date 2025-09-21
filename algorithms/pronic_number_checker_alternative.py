from math import sqrt

def checkPronic(X):
    for i in range(X):
        if i*(i + 1) == X:
            bool = 'Yes'
            break
        else:
            bool = 'No'

    return bool


n = int(input())
print(checkPronic(n))