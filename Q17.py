def factorial(n):
    fact=1
    for i in range(1,n+1):
        fact*=i
    return fact

def odd_n(n):
    total=0
    for i in range(1,n+1,2):
        total+=(i**2)/factorial(i)
    return total

def even_n(n):
    total=0
    for i in range(2,n+1,2):
        total+=(i**2)/factorial(i)
    return total

n=int(input("Enter the value of n:"))
print("Sum of odd series:",odd_n(n))
print("sum of even series:",even_n(n))
