'''
Question: Divide two numbers, without using %, / , * operators.
Approach: By shift operator, check what is highest possible shift below the number. Quotient added would 1<<k for that step.
Keep adding the quotient until the number becomes smaller than divisor. 
Example: 
dividend= 22 , divisor= 3, ans=0
3*2**0=3 <22 , alright 
3*2**1=6 <22, alright
3*2**2=12 <22, alright
3* 2**3=24 >22, stop
Separate 12 from original dividend 22 and add its quotient to ans i.e. 2**2 or 1<<2=4

dividend=22-12=10, div=3, ans=4
3*2**1=6 , would be highest possible thing which could be separated from 10 this time because 3*2**2=12>10. 

dividend=10-6=4, div=3, ans=4+2**1=6
3*2**0=3, would satisfy. 
ans=6+2**0=7

dividend=4-3=1, div=3, ans=7
STOP because 1<3. i.e. dividend<divisor. Also Note that 1 is remainder.
'''
y,x=list(map(int, input().split()))
def fun(n, m, count):
    print(n,m, count)
    if m>n:
        if count&1:
            return 1
        else:
            return 0
    k=0 
    while True:
        if m<<k == n:
            return 1<<k
        elif m<<k > n:
            return (1<<k)- (fun((m<<k)-n, m, count+1))
        k+=1
if( y>=0 and x>0 ) or (y<=0 and x<0):
    
    print(fun(y, x, 0))
else:
    print(-fun(abs(y), abs(x),0))
