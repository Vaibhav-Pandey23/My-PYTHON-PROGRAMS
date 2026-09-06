'''
Problem Statement: Given an integer array nums of size n containing values from [1, n] and each value appears exactly once in the array, except for A, which appears twice and B which is missing.
Return the values A and B, as an array of size 2, where A appears in the 0-th index and B in the 1st index.

Note: You are not allowed to modify the original array.
'''
# Approach-1 by taking the summation 
arr = [3, 5, 4, 1, 1] 
n=len(arr)
total_sum=(n*(n+1))//2
array_sum=0

total_square_sum=(n*(n+1)*(2*n+1))//6
array_square_sum=0
for i in range(n):
    array_sum+=arr[i]
    array_square_sum+=(arr[i]*arr[i])

diff=total_sum-array_sum
sq_diff=total_square_sum-array_square_sum
if(diff<0):
    absolute_diff=-diff
else:
    absolute_diff=diff

for i in range(1, n-absolute_diff+1):
    if(diff>0):
        if(sq_diff==((i+diff)*(i+diff))-i*i):
            print([i, i+diff])
    else:
        if(sq_diff==((i+diff)*(i+diff))-i*i):
            print([i, i+diff])

# Approach 2: Using Xor and bit manipulation
# intution: by observation, xr will store xor of repeated and missing elements.
xr=0
for i in range(n):
    xr=xr^arr[i]^(i+1)

# Intution: Main problem is to separate that repeated and missing element (x and y) from xr.
# To fix this, we take help of bit manipulation. 
# Since these two are distinct non zero elements, will differ on atleast one bit.
# On that bit this xr will store 1. so we first iterate on xr to check the first 1 in xr from right
# Clutch step: we differentiate the elements of the array whether they are club of 1 or club of 0.
# Since the repeated element and missing element will appear odd times in combined set of original array and array till N i.e. 3 and 1 respectively 
# Note that we dont actually create the combined array. After all we have to take Xor of each club separately
# Also Note that one element will appear repeatedly in one club only. Thus our count logic will work. 
# Other elements appearing two times will cancel, and only {repeated, missing} elements will be SEPARATELY present. 

bitsno=0
while True:
    if((xr & (1<<bitsno))!=0):
        break
    bitsno+=1
zero_club=0
one_club=0
for i in range(len(arr)):
    if ((arr[i] & (1<<bitsno))==0):
        zero_club^=arr[i]
    else:
        one_club^=arr[i]

for i in range(1,n+1):
    if ((i & (1<<bitsno))==0):
        zero_club^=i
    else:
        one_club^=i


for i in range(len(arr)):
    if(arr[i]==zero_club):
        print([zero_club, one_club])
        break
else:
    print([one_club, zero_club])

