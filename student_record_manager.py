student_records ={}

def add_student(name,age,courses):
    if name in student_records:
        return f"Student '{name}' is already exists."
    else:
        student_records[name]={
        'age':age,
       'grades':set(),
        'courses':courses
        }
        return f"Student '{name}' added successfully."
def add_grade(name,grade):
    if name in student_records:
        student_records[name]["grades"].add(grade)
        return f"Grade {grade} added for student '{name}'."
    else:
        return f"Student '{name}' not found."
    
def is_enrolled(name,course):
    if name in student_records:
        if course in student_records[name]['courses']:
            return True
        else:
            return False
    else:
        print(f"Student '{name}' not found.")
        return False
def calculate_average_grade(name):
    if name in student_records:
        if student_records[name]['grades']:
            sum_of_grades=0
            count=0
            for grade in student_records[name]['grades']:
                    sum_of_grades+=grade
                    count+=1
            average=sum_of_grades/count
            return average
        else:
            return 0
    else:
        print(f"Student '{name}' not found.")

def list_students_by_course(course):
    student_list=[]
    for name in student_records:
        for c in student_records[name]['courses']:
            if course in c:
                student_list.append(name)
    return student_list   

def filter_top_students(threshold):
    topper_list = []
    for name in student_records:
          avg=calculate_average_grade(name)
          if avg > threshold:
            topper_list.append(name)
        
    return topper_list
    
while True:
    print("\n---------List of Operation---------")
    print("1.Add student record ")
    print("2.Add grade")
    print('3.Check whether student enroled to the course')
    print("4.Calculate the average of student's grade")
    print('5.List the student by course')
    print('6.Topper list')
    print('7.Exit')
    ch=int(input("Enter your choice (1-7) : "))
    match(ch):
        case 1: 
            name=input("Enter the student name : ")
            age=int(input('Enter the age : '))
            courses=input("Enter the List of courses seperated by space : ").split()
            status=add_student(name,age,courses)
            print(status)
        case 2:
            name=input('Enter the student name : ')
            grade=int(input("Enter the grade :"))
            status=add_grade(name,grade)
            print(status)
        case 3:
            name=input('Enter the student name : ')
            course=input("Enter the course : ")
            result=is_enrolled(name,course)
            if result:
                print(f"'{name}' is enrolled for the course {course}")
            else:
                print(f"'{name}' is not enrolled for the course {course}")
        case 4:
            name=input('Enter the student name : ')
            avg=calculate_average_grade(name)
            print(f'The average grade of {name} is {avg}')
        case 5:
            course=input("Enter the course name : ")
            course_student_list=list_students_by_course(course)
            print(f'The list of student enrolled for the course {course} are : ')
            print(course_student_list)
        case 6:
            threshold=int(input("Enter the thresold value : "))
            topper_list =filter_top_students(threshold)
            print("The topper_list: ")
            print(topper_list)
        case 7:
            print("Exiting.......")
            break
        case _:
            print("Invalid input, try again")

