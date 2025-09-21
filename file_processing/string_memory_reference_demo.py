a=5
b=a

print(id(a),id(b))

a=a+1
print(id(a),id(b))
c=a
print(id(a),id(b),id(c))
print(a,b,c)