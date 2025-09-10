def checkHarshadNo(number):
    sum = 0
    while number > 0:
        rem = number % 10
        sum = rem + sum
        number = number // 10

    if number % sum == 0:
        bool=True
    else:
        bool=False

    return bool


number = int(input())
if(checkHarshadNo(number)):
    print("Yes")
else:
    print("No")


