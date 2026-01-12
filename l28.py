i=1
a=2
count=0
while (count<107):
    a=2
    i=i+1
    while(i%a!=0):
        a=a+1
    if(i==a):
        count=count+1
print(" ",i)