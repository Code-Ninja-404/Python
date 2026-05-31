def sum(a,b):
    return a+b 

def sub(a,b):
    return a-b

def multi(a,b):
    return a*b

def div(a,b):
    try:
       if b==0:
           raise ZeroDivisionError
       else:
           return a/b
    except ZeroDivisionError:
        print("Number cannot be divided by zero")

a=float(input("Enter the number: "))
b=float(input("Enter the second number: "))

x=sum(a,b)
print("Value of x is:", x)

y=div(a,b)
print("Value of y is:", y)



