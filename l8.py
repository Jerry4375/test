sum=0
n=int(input("How many number:...."))
for i in range(1,(2*n)+1):
    if (i%2!=0):
        print("  ",i)
        sum=sum+i
        if (i%2==0):
            sum=sum-i

print("The answer is:....",sum)
