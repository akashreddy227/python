a=int(input("Enter a number: "))
b=int(input("Enter another number: "))
a=a&b
print("Bitwise AND is: ",a)
a=a|b
print("Bitwise OR is: ",a)
a=a^b
print("Bitwise XOR is: ",a)
a=~a
print("Bitwise NOT is: ",a) 
a=a<<2
print("Bitwise Left Shift is: ",a)  
a=a>>2
print("Bitwise Right Shift is: ",a)
