ans1=1
ans2=1
ans3=1
n=int(input("Enter n:...."))
r=int(input("Enter r:...."))

for i in range(1,n+1):
    ans1=ans1*i

for j in range(1,r+1):
    ans2=ans2*j

sub=n-r

for k in range(1,sub+1):
    ans3=ans3*k

ans=ans1/(ans2*ans3)

print("The answer is:.....",ans)


