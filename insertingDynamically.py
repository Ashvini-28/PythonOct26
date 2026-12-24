#INSERTING AND UPDATING DYNAMICALLY

import mysql.connector


con=mysql.connector.connect(user="root",
password="Ashvini@28",
host="localhost",
port=3306,
database="FortuneCloud")

en=int(input("enter employee id:"))
esl=int(input("enter updated salary:"))
cur=con.cursor()
q="update employees set esal = %s where eno=%s"
cur.execute(q,(en,esl))

con.commit()
# cur=con.cursor()
# en=int(input("enter employee id:"))
# enm=input("enter employee name:")
# esal=int(input("enter salary:"))


# q="insert into employees(eno,ename,esal)values(%s,%s,%s)"
# cur.execute(q,(en,enm,esal))
# con.commit()

print("-----------------")
q="select * from employees"
cur.execute(q)
data=cur.fetchall()
print(data)
cur.close()
con.close()

