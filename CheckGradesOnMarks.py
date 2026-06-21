#Input marks from user
marks = float(input("Enter marks: "))

#Check grade of students for marks base
if marks > 90:
    print("A grade")
elif marks > 75:
    print("B grade")
elif marks > 60:
    print("C grade")
elif marks > 30:
    print("D grade")
else:
    print("F grade is fail")