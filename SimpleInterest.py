#Input principle, rate, time from user
principle = float(input("Enter the principle: "))
rate = float(input("Enter the rate: "))
time = float(input("Enter the time:: "))

#Create variable for store result of simple interest
result = principle * rate * time / 100

#Print simple interest
print("Simple interest is: ", result)