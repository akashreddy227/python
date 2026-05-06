#Wap to find middle among three numbers
a=int(input("Enter the value of a:"))
b=int(input("Enter the value of b:"))
c=int(input("Enter the value of c:"))
if (a<b and a>c) or (a>b and a<c):
    print("a is middle number")
elif(b>a and b<c) or (b<a and b>c):
    print("b is middle number")
else:   
    print("c is middle number")
