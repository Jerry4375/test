n=int(input("How many number:...."))
num=2
d=2
count=0
while(count<n):
    d=2
    while(num%d!=0):
        d=d+1
    if (num==d):
        print(" ",num)
        count=count+1
    num=num+1

