a=int(input("Enter number1:"))
b=int(input("Enter number2:"))

while b!=0:
    a,b=b,a%b

print("GCD:",a)
