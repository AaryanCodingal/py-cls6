def add(x, y):
    return(x + y)

def subtract(x, y):
    return(x - y)

def multiply(x, y):
    return(x * y)

def divide(x, y):
    return(x / y)


num1 = int(input("enter your number: "))
num2 = int(input("enter your number: "))
product = multiply(num1, num2)
quotient = divide(num1, num2)


print("sum :", add(num1, num2))
print("difference :", subtract(num1, num2))
print("product: ", product)
print("quotient: ", quotient)