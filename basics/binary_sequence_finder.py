def seq_finder(n):
    result=0
    count=0
    saved_count=0
    flag=0

    binary = str(bin(n))
    print(binary)
    length = len(binary)
    for i in range (2,len(binary)):
        if flag==0 and binary[i]=='1':
            count = count + 1
            if (saved_count < count):
                saved_count = count
        elif flag==1 and binary[i]=='1':
            count=count+1
            flag=0
        elif flag==0 and binary[i]=='0':
            if(saved_count<count):
                saved_count = count
            count = 0
            flag=1

    return saved_count


# def print_dec(n):
#     ar=0
#     for i in range(n):
#         ar+=pow(2,i)
#     print(ar)
#

num=int(input())
#print(seq_finder(num))
counter=seq_finder(num)
print(counter)
# print_dec(counter)