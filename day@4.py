"""#if number is zero print like"Entered number is Zero
n = int(input())
if n==0:
    print("Enter number is zero")
print("program is done")
#check if number is zero or not
num = int(input("enter a number:"))
if num == 0:
    print("Number is zero")
else:
    print("number is not zero")
#checking even or odd
num=int(input())
if num%2==0:
    print("number is even")
else:
    print("number is odd")"""

#checking number is -ve even,-ve odd,+ve even,+ve odd 
num=int(input())
if (num%2==0 and num>=0):
    print("number is positive even")
elif(num%2==0 and num<0):
    print("number is negative even")
elif(num%2!=0 and num>=0):
    print("number is positive odd")
else:
    print("number is negative odd")
    
    

    

