#Three ways to for loops
"""for i in range(11):#type 1
    print(i)
print("\n")
for i in range(1,11):#type 2
    print(i)
print("\n")
for i in range(1,11,3):#type 3
    print(i)"""

#wap t find sum of 1 to n numbrs
n=int(input("Enter n value:"))
sum=0
for i in range(1,n+1):
    sum=sum+i
print("The sum of", n," numbers:",sum)