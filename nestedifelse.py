#Wap to find pass of fail using nested if-else statement
marks=int(input("Enter the marks:"))
if marks>=35:
    if marks>=80:
        print("congrats! you got A Grade")
    else:
        print("congrats! you got B Grade")
else:
    print("You are FAIL!")
