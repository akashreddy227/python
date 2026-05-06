str=input("Enter value:")
v=0
c=0
d=0
for ch in str:
    if ch in "AEIOUaeiou":
        v=v+1
    elif ch.isalpha():
        c=c+1
    elif ch.isdigit():
        d=d+1
print("Total vowels:",v)
print("Total consonents:",c)
print("Total digits:",d)