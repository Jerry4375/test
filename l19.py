sum=0
n=int(input("How many number:...."))
num=int(input("Enter the number:..."))
max=num
min=num
sum=num
for i in range(1,n):
    num=int(input("Enter the number:...."))
    if (num>max):
        max=num

    if(num<min):
        min=num
    sum=sum+num

avg=sum/n
range=max-min
print("The maximum number is:",max)
print("The minimum number is:",min)
print("The range is:",range)
print("The average is:",avg)
print("The sum is:",sum)
print("The count is:",n)

