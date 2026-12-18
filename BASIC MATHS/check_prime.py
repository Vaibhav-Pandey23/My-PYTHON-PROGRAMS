import sys
n=input("Enter the number")

# vague cases : 0,1, floating , negative numbers 
if(n=='0' or n=='1'):
    print("Nither Prime nor Composite")
    sys.exit()
elif(n.find('.')!=-1 or int(n)<0):
    print("chup sasure")
    sys.exit()

# checking for valid numbers
n=int(n)
for i in range(2, n//2+1):
    if(n%i==0):
        print("Composite")
        break
else:
    print("Prime")