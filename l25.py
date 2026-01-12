count=0
n=int(input("Enter th number:"))
for i in range(2,n+1):
    j=2
    while(i%j!=0):
        j+=1
    if(i==j):
        sum=sum+i
        count+=1
print("The sum is:",sum)
print("Number of the prime number:",count)
