#Get number of pattens for user
def get():
    return int(input("Enter the number or pattens: "))

num = get()

#Print right half pyramid for loops
def rightHalfPyramid(num):
    for i in range(1, num + 1):
        for j in range(i):
            print("*", end=" ")
        print()
        
#Print reverse right half pyramid for loops
def reverseRightHalfPyramid(num):
    i = num
    while i >= 1:
        j = 1
        while j <= i:
            print("*", end=" ")
            j += 1
        print()
        i -= 1


#Print left half pyramid for loops
def leftHalfPyramid(num):
    for i in range(1, num + 1):
        for j in range(1, num - i + 1):
            print(" ", end=" ")
            
        for j in range(1, i + 1):
            print("*", end=" ")
            
        print()
        

#Call all pyramid functions
rightHalfPyramid(num)      
print() 
reverseRightHalfPyramid(num)
print()
leftHalfPyramid(num)