n=int(input("Enter the number"))
sum=0
product=1
m=n
while n>0:
    d=n%10
    sum=sum+d
    product=product*d
    n=n//10
if sum==product:
    print(m,"is a spy number")
else:
    print(m,"is not a spy number")
#if 123 is a spy number then
#1+2+3==1*2*3