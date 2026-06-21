#Get the numbers from user for calculater
num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))

#Used while loop for calculater
i = 0
while i < 5:
  #Get the operator from user to perfome any result
  operator = str(input("Enter the operator +, -, *, /, %: "))
  #put if statment for user chose then work any arthimetic operator
  if operator == "+":
    print("Adition is: ", num1 + num2)
  elif operator == "-":
    print("Subscribe is: ", num1 - num2)
  elif operator == "*":
    print("Multiple is: ", num1 * num2)
  elif operator == "/":
    print("Divided is: ", num1 / num2)
  elif operator == "%":
    print("Modules is: ", num1 % num2)
  else :
    print("It's ilegal operator")
  i += 1
