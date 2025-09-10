rows = int(input())
col = int(input())

max_stars = (2*rows)+(2*col)-3
s = int(max_stars/2)

for i in range(1,col+1):
    for j in range(1,rows+1):
        for space in range(max_stars-(3+j+i)):
            print(end="_")
        for x in range((2*j)+(2*i)-3):
            print("*",end="")

        print()

for y in range(2):
    for z in range(s):
        print("_",end="")
    print("*")
print("******* \n")