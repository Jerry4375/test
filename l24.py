num=int(input("Enter number"))
d=2
while num%d != 0:
    d=d+1

if(num==d):
    print("Prime")
else:
    print("Not Prime")