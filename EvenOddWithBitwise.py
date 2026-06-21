#Input number from user
num = int(input("Enter the first number: "))

#Used if statement for check even odd help of bitwise operator
if num & 1:
    print("The number is odd")
else:
    print("The number is even")