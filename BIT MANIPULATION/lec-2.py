# To remember 
# n&1 --> odd
# n& n-1--> it sets off the rightmost bit
# 
import math
n=int(input())

# Trapti ma'am wala tareeka. 
#swap using 2 variables
a=5
b=6
a=a+b# a=11
b=a-b# b=5
a=a-b #a=6
print(a,b)
# print(math.floor(math.sqrt(25))) # 5.0
print(13&(~(1<<2)))

# check if the ith bit is set or not
i=int(input())
if (1<<i) & n:
    print("set")
else:
    print("Not set")

# check if the number is odd or not
if n&1:
    print("odd")
else:
    print("even")

#check if the number is power of 2 or not
if n&n-1:
    print("No")
else:
    print("yes")

# count the number of set bits
x=n
count=0
while x!=0:
    count+=1
    x=x&x-1
print("count")

#set the rightmost unset bit
print(n|n+1)

#swap two number
a=a^b
b=a^b
a=a^b
