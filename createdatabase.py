import mysql.connector


con=mysql.connector.connect(user="root",
password="Ashvini@28",
host="localhost",
port=3306)

print(con)

if con.is_connected():
    print("MySQL Connected Successfully!")

#create database FortuneCloud-------

cur=con.cursor()
# q="create database FortuneCloud"
# cur.execute(q)

# cur.execute("use FortuneCloud")
# q="create table employees(eno int, ename varchar(20),esal int)"

# cur.execute(q)


#inserted record in table-----

#cur.execute("use FortuneCloud")
# q="insert into employees(eno,ename,esal)values(101,'tom',35000)"
# cur.execute(q)
# con.commit()



#INSERTING MULTIPLE RECORDS IN SINGLE QUERY

# cur.execute("use FortuneCloud")
# q="insert into employees(eno,ename,esal)values(102,'jack',45000),(103,'jullee',46000)"
# cur.execute(q)
# con.commit()


#UPDADET THE SALARY OF FIRST COLUMN

cur.execute("use FortuneCloud")
q = "UPDATE employees SET esal = 50000 WHERE ename = 'tom'"

cur.execute(q)
con.commit()
print("Record updated successfully")
print("f{cur.rowcount}record updated")



#cur.execute("use FortuneCloud")
# q = "select * from employees"
# cur.execute(q)

# data = cur.fetchall()
# for row in data:
#     print(row)
# con.commit()


cur.close()
con.close()