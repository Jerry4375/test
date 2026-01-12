sum=0
n=int(input('How many numbers'))
for i in range(1,n+1):
    print(i,'  ')
    sum=sum+(i*i)
print("The answer is:...",sum)