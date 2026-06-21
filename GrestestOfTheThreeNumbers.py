#Input the numbers from user
num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))
num3 = int(input("Enter the third number: "))

#Put the if startment for check which number is grestest
if num1 == num2 and num3 > num1:
    print("Num1 and Num2 is equal but Num3 is grestest")
elif num2 == num3 and num1 > num2:
    print("Num2 and Num3 is equal but Num1 is grestest")
elif num3 == num1 and num2 > num3:
    print("Num3 and Num1 is equal but Num2 is grestest")
elif num1 == num2 and num3 < num1:
    print("Num1 and Num2 is grestest")
elif num2 == num3 and num1 < num2:
    print("Num2 and Num3 is grestest")
elif num3 == num1 and num2 < num1:
    print("Num3 and Num1 is grestest")
elif num1 > num2 and num1 > num3:
    print("Num1 is grestest")
elif num2 > num1 and num2 > num3:
    print("Num2 is grestest")
elif num3 > num1 and num3 > num2:
    print("Num3 is grestest")
else:
    print("All numbers are equal")