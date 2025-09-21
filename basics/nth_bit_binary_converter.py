def Decimal_Binary(dec):
    binaryno = []
    i = 0
    while dec > 0:
        binaryno[i] = (dec % 2)
        dec = dec // 2
        i += 1

    return(binaryno)

dec = int(input())
# nth_bit = int(input())
print(Decimal_Binary(dec))

