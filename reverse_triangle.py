row = 5
for i in range(row):
    for j in range(i):
        print("_",end=" ")
    for j in range(row-i):
        print("*",end=" ")
    print()