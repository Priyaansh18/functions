def intro(name):
    print("Heloo Good Morning! I am",name)

username = input("enter your name")
intro(username)

#factorial of a number usinf recursion

def recur_factorial(n):
    if n==1:
        return n
    else:
        return n*recur_factorial(n-1)
    
num= int(input("Enter a number!"))

#Check if number is negative
if num<0:
    print("sorry! factorial doesnt exist for negative numbers!")

elif num==0:
    print("The factorial of 0 is 1")

else:
    print("the factoral of",num,"is",recur_factorial(num))
