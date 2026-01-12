n=int(input("Enter the number:...."))
sum=0
for i in range(1,n):
    if (n%i==0):
        print(" ",i)
        sum=sum+i
        if (n%i!=0):
            sum=sum-i
if (sum==n):
    print("This is a perfect number.")
else:
    print("This is not a perfect number.")
