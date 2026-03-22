#program make a simple calculator

def add(x,y):
    return x+y

def subtract(x,y):
    return x-y

def multiply(x,y):
    return x*y

def divide(x,y):
    return x/y

num1=int(input("enter your first number:"))
num2=int(input("enter your second number:"))

print("addition of two numbers",add(num1,num2))
print("subtraction of two numbers ",subtract(num1,num2))
print("multiplication of two numbers",multiply(num1,num2))
print("Division of two numbers",divide(num1,num2))