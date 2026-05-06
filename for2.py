#print n to 1 using for loop
"""n=int(input("Enter a number: "))
for i in range(n,0,-1):
    print(i)
print("\n")
# print 10 to 1 using for loop
for i in range(10,0,-1):
    print(i)"""

#Cube of  natural numbers
"""n=int(input("Enter n value:"))
sum=0
for i in range(1,n+1):
    print(i*i*i)
    sum=sum+(i*i*i)
print("The cubes sum of 1 to",n,"is:",sum)"""

#Wap to get number of digits in a number
"""n=int(input("Enter n vaue:"))
m=n
count=0
sum=0
rev=0
square=0
pro=1
while(n>0):
    rem=n%10
    sum+=rem
    rev=(rev*10)+rem
    square+=(rem*rem)
    pro=pro*rem
    count+=1
    n=n//10
print("Digits in",m,"is:",count)
print("Sum of digits in",m,"is:",sum)
print("Product of digits in",m,"is:",pro)
print("Sum of  squares of digits in",m,"is:",square)
print("Reverse of a number",m,"is:",rev)
if m==rev:
    print(rev,"is a palindrome")
else:
    print(m,"is not a palindrome")"""

#Wap to find numbr is amstrong or not
"""n=int(input("Enter n value:"))
sum=0
n=abs(n)
m=n
while(n>0):
    sum+=(n%10)*(n%10)*(n%10)
    n=n//10
if m==sum:
    print(m,"is amstrong number")
else:
    print(m,"is not amstrong number")"""

#Wap to find factorial of a number
"""n=int(input("Enter n value:"))
fact=1
m=n
while(n>0):
    fact=fact*n
    n=n-1
print("The factorial of",m,"is:",fact)"""

#Wap to print 1 to n even numbers
n=int(input("Enter n value:"))
for i in range(2,n+1):
     if i%2==0:
      print(i)