#Input user Age
age = int(input("Enter your age: "))

#Used if statement for check the user is child, teenager, adult, and senior on age
if age < 13:
    print("You are child")
elif age < 20:
    print("You are teenager")
elif age < 60:
    print("You are adult")
else:
    print("You are senior")