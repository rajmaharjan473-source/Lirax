if 1==1:
    print("this is true")
    print("this is code block")

if 2>=2:
    print("this is 2nd condition")

else:
    print("this is false condition")

marks = 8000
if marks>=80 and marks<=100:
    print("Distinction")
elif marks>=60 and marks<80:
    print("First Division")
elif marks>=50 and marks<60:
    print("second division")
else:
    print("Fail or wrong input")

print('------------------------------'*3)
marks = 90
if marks>=80 and marks<=100:
    print("Distinction")
    if marks == 100:
        print("Topper")
    elif marks==80:
        print("Lucky")

elif marks>=60 and marks<80:
    print("first division")

gender = "M"

if gender == "M":
    print("Male")
else:
    print("Female")


data = "Male" if gender == "M" else "Female"
print(data)


student_marks = int(input("Enter the student marks"))
attendance_percentage = int(input("Enter the student attendance"))
family_income = int(input("Enter the family income"))

if student_marks>=85:
    if attendance_percentage>=90:
        if family_income<300000:
            print("Full Scholarship")
        else:
            print ("Half Scholarship")
    else:
        print("Attendance too low")            
else:
    print("Not eligible")





    