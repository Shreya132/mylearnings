name="Shreya"
age=19
course="artificial intelligence and data science"
print(name)
print (course)
print(age)

#even or odd
num= int (input())
if num%2==0:
    print("Its even")
else:
    print("Its odd")

#largest of 3
a=int (input())
b=int(input())
c=int(input())
if a>b:
    if a>c:
        print(f"{a} is largest") 
    else:
        print(f"{c} is largest")
else:
    if b> c:
        print(f"{b} is largest")
    else:
        print(f"{c} is largest")
# positive negative or zero
num=int (input())
if num>0:
    print("Positive")
if num<0:
    print("Negative")
if (num==0):
    print("Zer0")


 #Student Percentage
m1=int(input())
m2=int(input())    
m3=int(input())
m4=int(input())
m5=int(input())
total=500
print("percentage is ",(m1+m2+m3+m4+m5)/total*100)

#grade
percentage = (m1 + m2 + m3 + m4 + m5) / total * 100
if percentage >= 90:
    print("Grade: A")
elif percentage >= 80:
    print("Grade: B")       
elif percentage >= 70:
    print("Grade: C")
elif percentage >= 60:
    print("Grade: D")
else:
    print("Grade: F")





# Project: Student Record Management
# Concepts: Tuples, Sets and Nested Dictionaries

# 1. Creating a tuple of student names
student_names = ("Bunny", "Naina", "Adhiti", "Avi", "Taran")

print("STUDENT NAMES")
for name in student_names:
    print(name)


# 2. Creating a set of unique subjects
subjects = {"English", "Chemistry", "Physics", "Finance"}

print("\nUNIQUE SUBJECTS")
for subject in subjects:
    print(subject)


# 3. Creating a nested dictionary of student records
details = {
    "S101": {
        "Name": student_names[0],
        "Age": 20,
        "CGPA": 8.4,
        "Department": "CSE"
    },
    "S102": {
        "Name": student_names[1],
        "Age": 19,
        "CGPA": 8.9,
        "Department": "ECE"
    },
    "S103": {
        "Name": student_names[2],
        "Age": 21,
        "CGPA": 7.8,
        "Department": "ME"
    },
    "S104": {
        "Name": student_names[3],
        "Age": 20,
        "CGPA": 9.1,
        "Department": "CSE"
    },
    "S105": {
        "Name": student_names[4],
        "Age": 22,
        "CGPA": 8.2,
        "Department": "IT"
    }
}


# 4. Adding a new student
details["S106"] = {
    "Name": "Neha",
    "Age": 19,
    "CGPA": 8.7,
    "Department": "AIDS"
}


# 5. Updating the CGPA of an existing student
details["S103"]["CGPA"] = 8.3


# 6. Displaying all student records using a loop
print("\nSTUDENT RECORDS")

for student_id, student in details.items():
    print(
        f"ID: {student_id} | "
        f"Name: {student['Name']} | "
        f"Age: {student['Age']} | "
        f"CGPA: {student['CGPA']:.2f} | "
        f"Department: {student['Department']}"
    )


# 7. Displaying the total number of students
print("\nTotal Students:", len(details))

