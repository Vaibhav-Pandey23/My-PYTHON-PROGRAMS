n=int(input("Enter the number"))
# Since factors always occur in pairs.
for i in range(1, int(n**(0.5))+1):
    if(n%i==0):
        if(i*i==n):
            print(i)
        else:
            print(i , n//i)