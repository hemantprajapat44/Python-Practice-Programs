#Input principle, rate, and time from user
principle = float(input("Enter the principle: "))
rate = float(input("Enter the rate: "))
time = float(input("Enter the time: "))

#It used formula to calculate compount interest
a = principle * (1 + rate/100) ** time
result = a - principle

#Print Amount
print("Amount: ", a)
#Print compount interest
print("Compount interest is: ", result)