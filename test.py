name = input("Enter file:")
if len(name) < 1: name = "mbox-short.txt"
handle = open(name)

emaildic = dict()
for i in handle:
    if i.startswith('From '):
        x = i.split()
        var = x[1]
        emaildic = emaildic(var, 0) + 1
    else:
        continue

a = 0
for y in emaildic:
    q = y.value()
    if  q >= a:
        a = q
    else:
        continue

print(y.key(), q)