import re
from threading import active_count

#1.compile/finditer

pattern=re.compile("Python")
s1="Python is easy,Python is cool"
match=pattern.finditer(s1)
for i in match:
    print("start index:",i.start())
    print("Matched string:",i.group())
    print("end index:",i.end())


p=input("Enter the pattern:")
s1=input("Enter the string:")
pattern=re.compile(p)
match=pattern.finditer(s1)
for i in match:
    print("start index:",i.start())
    print("Matched string:",i.group())
    print("end index:",i.end())
    print("------------------------------")


    counter+=1

    print("number of matches:",counter)


#2.finditer() of re module returns an iterator yielding match objects for all non-overlapping matches of the pattern in the string. It allows you to iterate over the matches one by one, providing access to the matched substrings and their positions in the original string. 
p=input("Enter the pattern:")
s1=input("Enter the string:")
match=re.finditer(p,s1)
for i in match:
    print("start index:",i.start())
    print("Matched string:",i.group())
    print("end index:",i.end())
    print("------------------------------")