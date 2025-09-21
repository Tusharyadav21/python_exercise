vowels = ["a", "e", "i", "o", "u"]

string = "tushar"

count = 0
for i in string:
    if i in vowels:
        count += 1

i = len(string)
while i:
    if string[i - 1] in vowels:
        count += 1
    i -= 1

print(count)
