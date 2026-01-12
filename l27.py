sum=0
p=2
i=1
while(i<=203):
    j=2
    while(p%j!=0):
        j+=1
    if(p==j):
        sum=sum+p
        i+=1
    p+=1
print("The sum of prime number:",sum)