import os 
import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from database.connection import create_connection 
from models.student import Student
class Service:
    #1.get admision of the student
     def create_table(self):
          conn=create_connection()
          conn.cursor()#cursor is a pointer which is use to execute the query the sql query and move into databse
          cursor=conn.cursor()
          #here we are executing sql command using the python files
          cursor.execute("""create table if not exists student(id integer primary key autoincrement,name text,age int,course text,email text)""")

          conn.commit()
          conn.close()

    #2.insert the one student information
     def add_student(self,student):
          conn=create_connection()
          cursor=conn.cursor()
          cursor.execute("insert into student(name,age ,course,email) values (? , ? ,? ,?)",
          (student.name,student.age,student.course,student.email))
          conn.commit()
          conn.close()
    #3.update student detail
     def update_student(self,id,student):
          conn=create_connection()
          cur=conn.cursor()
          query1='update student set name=?  where id =?'

          cur.execute(query1,(student,id))
    # this method is view for detaling data
     def view_student(self):
          conn=create_connection()
          cur=conn.cursor()
          cur.execute("select *from student")
          data=cur.fetchall()
          return data
    # delet method 
     def delet_student(self,id):
          conn=create_connection()
          cur=conn.cursor()
          query='delete from student where id=?'
          cur.execute(query,(id,))

    
          conn.commit()
          if cur.rowcount > 0:
           print("Delete successfully")
          else:
            print("No record found with this id")

          conn.close()



if __name__ =='__main__':
     obj=Service()
     obj.create_table()
     print('student table print sucesfully')
     s=Student(1,'vishal',24,'datascience','viahsal@gmail.com')
     obj.add_student(s)
     print('student detail print succesfully')
     data=obj.view_student()
     print(data)
     obj.delet_student(1)
    
     print('delet succesfully')
     print("After Delete:")
     data=obj.view_student()
     print(data)

    #3.insert inquiry about the students
    #4.delete the entry of the student
