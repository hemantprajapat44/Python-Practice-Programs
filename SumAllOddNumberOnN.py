#Input the number from user
num = int(input("Enter the number: "))

#Create variable for store sum of odd number on n 
sum = 0

#Used for loop to sum of all odd number on n
for i in range(1, num + 1, 2):
    if i % 2 != 0:
        sum += i
        

#Print sum of all odd num        
print("Sum =", sum)