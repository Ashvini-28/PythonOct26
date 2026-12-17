import re


#character classes [abc],[^abc],[a-z],[A-Z],[0-9],[A-ZA-Z0-9],[^A-ZA-Z0-9]

# s1=input("enter main string:")
# pattern=input("enter pattern to search:")
# match=re.finditer(pattern,s1)
# for i in match:
    #print("start index:",i.start())
    #print("matched word:",i.group())
    #print("end index:",i.end())
    #print("---------------")


#2. Predefined --\s, \S, \d, \D, \w, \W

# s1=input("enter main string:")
# pattern=input("enter pattern to search:")
# match=re.finditer(pattern,s1)
# for i in match:
#     print("Match word:",i.group())
#     print("--------------------")

#3.Quantifiers --a,a+,a*,a{m},a{n,m}
# s1=input("enter main string:")
# pattern=input("enter pattern to search:")
# match=re.finditer(pattern,s1)
# for i in match:
#     print("Match word:",i.group(),"----",i.start())
#     print("--------------------")


#4.matching at the beginning and end of the string --^, $

# s1=input("enter main string:")
# pattern=input("enter pattern to search:")
# match=re.match(pattern,s1)
# print(match)
# if match!=None:
#     print("Matched at start index:",match.start())
#     print(match.group())
# else:
#     print("not matched")


#5.full match --\A, \Z
# s1=input("enter main string:")
# pattern=input("enter pattern to search:")
# match=re.fullmatch(pattern,s1)
# print(match)
# if match!=None:
#     print("Matched at start index:",match.start())
#     print(match.group())
# else:
#     print("not matched")


#6.search

# s1=input("enter main string:")
# pattern=input("enter pattern to search:")
# match=re.search(pattern,s1)
# if match!=None:
#     print("Matched at start index:",match.start())
#     print(match.group())

# else:
#     print("not matched")

# s1=input("enter main string:")
# pattern=input("enter pattern to search:")
# match=re.search(pattern,s1,re.IGNORECASE)
# if match!=None:
#     print("Matched at start index:",match.start())
#     print(match.group())

# else:
#     print("not matched")



#7.findall
# s1=input("enter main string:")
# pattern=input("enter pattern to search:")
# l=re.findall(pattern,s1,re.IGNORECASE)
# print(l)

#8.sub,subn
# s1=input("enter main string:")
# s2=input("enter old pattern:")
# s3=input("enter new pattern:")
# l=re.sub(s2,s3,s1)
# print(l)
# s=re.subn(s2,s3,s1)
# print(s)


#9.split()

# s="Python%is@easy"
# s1=re.split("\W",s)
# print(s1)


#Q1. write a python program to check the valid phone number or not

# import re
# n= input("enter phone number:")
# m= re.fullmatch("[9-7][0-9]{9}",n)
# if m!=None:
#     print("valid phone number")
# else:
#     print("invalid phone number")

#Q2.write a python program to extract all the mobile numbers present in file  where numbers are mixed with normal text data

# s1=input("enter main string:")
# pattern=input("enter pattern to search:")
# l=re.findall(pattern,s1,re.IGNORECASE)
# print(l)

f1=open("abc.txt","r")
f2=open("abc1.txt","w")
for every_line in f1:
    l=re.findall("[7-9][0-9]{9}",every_line)
    for i in l:
        f2.write(i)
        f2.write("\n")
f1.close()
f2.close()
print("Mobile numbers extracted successfully.")