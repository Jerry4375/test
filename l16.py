n=int(input("How many number:..."))
x=int(input("Enter the value of x:...."))
a=1
ans=1
sum=0
for i in range(1,n+1):
    ans=1
    for j in range(1,a+1):
        ans=ans*x
    a+=2
    sum=sum+ans
    print(" ",ans)
print(" ",sum)


