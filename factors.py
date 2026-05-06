#Wap to find factors of a number
n=int(input("Enter n value:"))
count=0
i=1
while (i<=n):
    if n%i==0:
        print(i)
        count+=1
    i+=1
print("No.of factors of",n,"is:",count)
if count==2:
    print(n,"is prime")
else:
    print(n,"is not prime")    