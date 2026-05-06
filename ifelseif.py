#Wap to check whether the given number is even or odd or zero
num=int(input("Enter a number: "))
if num>0:
    if num%2==0:
        print("The number is even")
    elif num%2==1:
        print("The number is odd")
elif num==0:
    print("The number is zero")