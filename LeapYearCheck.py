#Input the year from user
year = int(input("Enter the year: "))

#Put the if statement for check the year is leap year or not leap year
if (year % 400 == 0) or (year % 4 == 0) and (year % 100 != 0):
    print("Year is leap year")
else:
    print("Year is not leap year")