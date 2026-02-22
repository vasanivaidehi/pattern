n=6
a=15
c=a//2+1

for i in range(1,a+1):
    for j in range(1,a+1):
        if i==1 or i==a or j==1 or j==a or i==c and j==c:
            print("0",end=" ")

        elif i>=2 and i<=7 and j>=i and j<=7:
            print(8-j,end=" ")

        elif i>=2 and i<=7 and j>=15-(i-1) and j<=14:
            print(14-j+1,end=" ")

        elif i>=9 and i<=14 and j>=2 and j<=16-i:
            print(j-1,end=" ")

        elif i>=9 and i<=14 and j>=9 and j<=9+(i-9):
            print(j-8,end=" ")

        else:
            print(" ",end=" ")

    print()
