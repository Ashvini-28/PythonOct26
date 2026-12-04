#range()--immutable

#a.range(x)

r1=range(20)
print(type(r1))
for x in r1:
    print(x)


#b.range(n1,n2)
r1=range(10,20)
print(type(r1))
for x in r1:
    print(x)

#c.range(n1,n2,step)

r1=range(0,10,2)
print(type(r1))
for x in r1:
    print(x)
