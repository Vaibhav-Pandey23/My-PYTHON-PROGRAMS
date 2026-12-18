# Standard approach
# A simple pattern for answer of xor from 1 to N
# n%4==1: 1
# n%4==2: N+1
# n%4==3: 0
# n%4==0: N

# My approach
def fun(e, o):
    if ((o-e+1)>>1)&1:
        return 1
    else:
        return 0
def main(x,y):
    # equal numbers
    if x==y:
        return 0
    # [odd, odd]
    if x&1 and y&1:
        return fun(x+1,y)^x
    # [even, odd]
    elif y&1:
        return fun(x,y)
    # [odd,even]
    elif x&1:
        return x^fun(x+1, y-1)^y
    #[even, even]
    else:
        return fun(x, y-1)^y
print(main(4, 10))





