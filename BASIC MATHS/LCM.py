def lcm(x,y):
    ans=1
    i=2
    while x!=1 or y!=1:
        count1=count2=0
        while x% i==0:
            count1+=1
            x//=i

        while y% i==0:
            count2+=1
            y//=i
        ans*=(i**(max(count1, count2)))
        i+=1
    return ans

# Standard solution: lcm(a,b)=(a*b)/gcd(a,b)
def lcm2(n1, n2):
    x=n1
    y=n2
    while x>0:
        y, x=x, y%x
    return ((n1*n2)//y)

    