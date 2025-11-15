def add(p,q):
    return p+q
def subtract(p,q):
    return p-q
def division(p,q):
    return p/q
def multiplication(p,q):
    return p*q
def modulo(p,q):
    return p%q
print("Now please sclect the operation")
print("A.Add")
print("B.Subtract")
print("C.division")
print("D.Multiplication")
print("E.Modulo")
option=(input("Enter your choice:"))
num1=int(input("Enter first number:"))
num2=int(input("Enter second number:"))
if(option=="A"):
    print(num1,"+",num2,"=",add(num1,num2))
elif(option=="B"):
    print(num1,"-",num2,"=",subtract(num1,num2))
elif(option=="C"):
    print(num1,"/",num2,"=",division(num1,num2))
elif(option=="D"):
    print(num1,"*",num2,"=",multiplication(num1,num2))
elif(option=="E"):
    print(num1,"%",num2,"=",modulo(num1,num2))
else:
    print("Wrong input")
    