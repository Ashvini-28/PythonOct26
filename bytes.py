#1.Bytes -immutable

x=[10,20,30]
print(x)
print("Datatype of x:",type(x))
b=bytes(x)
print("b=",b)
print("Datatype of b:",type(b))
print(b[1])
#b[1]=100#'bytes' object does not support item assignment


#2.bytesarray - mutable

x=[10,20,30]
print(x)
print("Datatype of x:",type(x))

ba=bytearray(x)
print("ba=",ba)
print("Datatype of ba:",type(ba))
ba[1]=100
print(ba[1])


