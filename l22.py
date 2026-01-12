sum=0
sum_p=0
n=int(input("How many number:.. "))
for j in range(1,n+1):
    num=int(input("Enter the number:..."))
    print("\n")
    i=2
    while(num%i!=0):
        i=i+1
    if(num==i):
        sum=sum+num
        sum_p=sum_p+1

print("There are"," ",sum_p," prime numbers.")
print("\nThe sum of the prime number is"," ",sum)
