n=int(input("Enter n value:"))
def fact(n):
    if n==0:
        return 1
    return n*fact(n-1)
f=fact(n)
print("the factorial is",f)