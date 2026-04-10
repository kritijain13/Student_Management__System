from models.student import Student
from services.student_service import Service
# creating the object of the service class
ser=Service()
ser.create_table()

while True:
    print('1.press to add student\n2.press2 to view all the students\n 3 press 3 to update the students details \n 4. press 4 to exit .')
    option=int(input('enter a number(options)'))
    if option==1:
        id=int(input('enter the id'))
        name=input('enter a name')
        age=int(input('enter a age'))
        course=input('enter the course')
        email=input('enter the email of the student')
        obj=Student(id,name,age,course,email)
        ser.add_student(obj)
        print('print succesfully')
    elif option==2:
        data=ser.view_student()
        print(data)
    elif option ==3:
        id=int(input('enter the idof the studnet '))
        ser.delet_student(id)
        print('the student data deleted from the database')
    else:
        print('enter the valid number')
    break