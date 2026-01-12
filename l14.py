ans1=1
ans2=0
n=int(input("How many number:...."))
for i in range(1,n+1):
    ans1=ans1*10
    print("  ",ans1-1)
    ans2=ans2+ans1
print("The sum of the series is:....",ans2)

