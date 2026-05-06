for i in range(1,6):
    for j in range(1,i+1):
        print("*",end=" ")
    print(" ")

#stars usinr while
i=1
while(i<6):
    j=1
    while(j<=i):
        print("*",end=" ")
        j+=1
    print(" ")
    i+=1    