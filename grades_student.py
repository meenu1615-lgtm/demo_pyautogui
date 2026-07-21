students = {}

while True:
    print("\nStudent Grade Manager")
    print("1. Add Student")
    print("2. View Student Grades")
    print("3.Exit")
    
    choice=input("enter your choice(1-3):")
    if choice=="1":
        name=input("enter student name:")
        marks=float(input("enter marks(0-100):"))
        if marks>=90:
            grade="A"
        elif marks>=80:
            grade="B"
        elif marks>=70:
            grade="C"
        elif marks>=60:
            grade="D"
        elif marks>=50:
            grade="E"
        else:
            grade="F"
        students[name]=grade
        print(f"{name} has been assigned grade{grade}.")
    elif choice=="2":
        if not students:
            print("no student records found.")
        else:
            print("\nStudent Grades:")
            for name,grade in students.items():
                print(f"{name}:Grade{grade}")
    elif choice=="3":
        print("exiting program, goodbye!")
        break
    else:
        print("invalid choice.please try again.")
        
            