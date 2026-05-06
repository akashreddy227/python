n=int(input("Enter the numer:"))
sum=0
for i in range(1,n):
    if n%i==0:
        sum=sum+i
if sum==n:
    print(n,"is perfect number")
else:
    print(n,"is not a perfect number")