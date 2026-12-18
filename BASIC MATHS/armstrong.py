n=int(input("Enter"))
digits=len(str(n))
check=0
temp=n
while temp!=0:
    rem=temp%10
    check+=rem**digits
    temp//=10
if(check==n):
    print('yes')
else:
    print("no")