def Decimal_Binary(num):
    if num > 1:
        Decimal_Binary(num // 2)
    print(num % 2, end='')


decimal = int(input())
Decimal_Binary(decimal)
