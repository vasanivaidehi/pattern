n=7
for i in range(n,0,-2):
    print(" "*(n-i),end="")
    for j in range(i):
        print("*",end=" ")
    print()


