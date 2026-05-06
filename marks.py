#Wap to find grades of a student based on 5 subject marks using if-elif-else statement
a=int(input("Enter marks of subject 1: "))
b=int(input("Enter marks of subject 2:"))
c=int(intput("Enter marks of subject 3:"))
d=int(input("Enter marks of subject 4:"))
e=int(input("Enter marks of subject 5:"))
total=a+b+c+d+e
per=(total/500)*100
print("Total marks are:",total)
print("Percentage is:",per)
if per>=90:
    print("Grade is A")
elif per>=80:
    print("Grade is B")
elif per>=70:
    print("Grade is C")
elif per>=60:
    print("Grade is D")
elif per>=50:
    print("Grade is E")
else:
    print("FAIL!")