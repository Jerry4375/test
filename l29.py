num=int(input("Enter the number:...."))
d=2
while (num>1):
    while (num%d==0):
        print(" ",d)
        num=num/d
    d=d+1
