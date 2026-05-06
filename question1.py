avg_marks=int(input("Enter AVG Marks:"))
atten=int(input("Entr attendence percentage:"))
family_income=int(input("Family Income:"))
if atten > 75:
    if family_income < 500000:
        if 100 >= avg_marks > 95:
            print("Elligible for scholaship")
            print("The amount is 50000 Rs")
        if 95 >= avg_marks > 90:
            print("Elligible for scholaship")
            print("The amount is 40000 Rs")
        if 90 >= avg_marks > 85:
            print("Elligible for scholaship")
            print("The amount is 30000 Rs")
    else:
        print("Not elligible for scholarship")
else:
     print("Not elligible for scholarship")