# Question: Each number will be appearing twice except two numbers which will be appearing once. Find those two numbers. 
# bucket approach
# Calculate xor of entire array. Only left xor will be those two unique numbers. a^b
# Since, it's given that the two numbers are distinct, they will have atleast one bit different.
# First find that bit using trick of unsetting the rightmost set bit, and calculating its xor with original number.
# This would give 1<<k, where k is position from the right of rightmost set bit.
# Using this 1<<k you can differentiate the number of array into two buckets, and calculating their xor's simultaneously 
# for both the buckets. All the pair numbers will always fall into one of buckets and will get cancelled in xor. 
# at the end you will be left with 2 unique numbers in two buckets [ b1, b2]
def fun(nums):
    n=len(nums)
    full_xor=0
    for i in range(n):
        full_xor^=nums[i]
    x=(full_xor& full_xor-1)^full_xor
    b1=0 # will have that particular bit on
    b2=0 # will have that particular bit off
    for i in range(n):
        if x&nums[i]:
            b2^=nums[i]
        else:
            b1^=nums[i]
    return [b1, b2]
print(fun([1,2,3,3,4,5,4,5,6,6]))
print(fun([3,3,4,5,4,1,5,6,6,2]))