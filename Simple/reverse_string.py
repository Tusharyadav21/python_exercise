string = "TUSHAR"

print(string[::-1])


for i in range(len(string), 0, -1):
    print(string[i - 1])


i = len(string)
while i:
    print(string[i - 1])
    i -= 1
