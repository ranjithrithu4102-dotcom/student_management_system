import csv
import os 

FILE_NAME="students.csv"
FIELDNAME=["id","name","age","course","marks"]




# -------------------- Load Data --------------------

def load_students():
    students=[]

    if os.path.exists(FILE_NAME):

        with open(FILE_NAME,"r",newline="")as file:
            reader=csv.DictReader(file)

            for row in reader:
                students.append(row)

    return students

# -------------------- Save Data --------------------

def save_students(students):

    with open(FILE_NAME,mode="w",newline="")as file:
        writer=csv.DictWriter(file,fieldnames=FIELDNAME)

        writer.writeheader()
        writer.writerows(students)
    
   
# -------------------- Add Student --------------------

def add_student(students):
    student_id=input("enter student ID:")
     

    for s in students:
        if s["id"] ==student_id:
            print("student ID already exists!")
            return


    name=input("enter name:")
    try:
        age=int(input("enter age:"))
        marks=int(input("enter marks:"))

    except ValueError:
        print("age and mark must be numbers!")    
        return
    
    course=input("enter course:")
   
    students.append({"id":student_id,"name":name,"age":str(age),"course":course,"marks":str(marks)})
    print ("student added successfully!")




# -------------------- View Student --------------------

def view_students(students):
    if not students:
        print("no students records found.")
        return

    print("\n--- Student Records ---")
    for s in students:
        print(f"""
ID     :{s['id']}
Name   :{s['name']}
Age    :{s['age']}
Course :{s['course']}
Marks  :{s['marks']}
------------------------
""")


# -------------------- Search Student --------------------

def search_student(students):
    student_id=input("enter student ID to search: ")

    for s in students:
        if s["id"]==student_id:
         
         print(f"""
ID     :{s['id']}
Name   :{s['name']}
Age    :{s['age']}
Course :{s['course']}
Marks  :{s['marks']}
------------------------
""")
         return
        
    print("student not found")    


# -------------------- Update Student --------------------

def update_student(students):
    student_id=input("enter student ID to update: ")

    for s in students:
       if  s["id"]==student_id:

          name = input("New Name: ")
          age = input("New Age: ")
          course = input("New Course: ")
          marks = input("New Marks: ")
     
          if name:
              s["name"]= name

          if age:
              s["age"]= age 

          if course:
              s["course"]= course      
           
          if marks:
              s["marks"]= marks  


          print("student update successfully")   
          return
 
    print("student not found.")      

# -------------------- Delete Student --------------------

def delete_student(students):
    student_id=input("enter student ID to delete:")

    for i ,s in enumerate(students):
        if s["id"]==student_id:
          students.pop(i)
          print("student delete successfully!")
          return  
    print("student not found")
      


# -------------------- Main Menu --------------------
students=load_students()

while True:
        print("""
========== Student Management System ==========
1. Add Student
2. View All Students
3. Search Student
4. Update Student
5. Delete Student
6. Exit
=============================================
""")

        choice= input("enter your choice (1-6):")
        if choice=="1":
            add_student(students)
        elif choice=="2":
            view_students(students)
        elif choice=="3":
            search_student(students)
        elif choice=="4":
            update_student(students)
        elif choice=="5":
            delete_student(students)
        elif choice=="6":
            save_students(students)
            print("data saved . program exit.")  
            break  
        else:
            print("invaild choice!")









