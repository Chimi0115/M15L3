def checknumber(num1,num2):
    if (num1 ^ num2) != 0:
        print("the numbers are not equal")
    else:
        print("both numbers are equal")

num1=int(input("Enter the first number"))
num2=int(input("Enter the second number"))

checknumber(num1,num2)