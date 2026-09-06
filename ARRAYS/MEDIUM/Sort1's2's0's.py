'''
Problem Statement: Given an array nums consisting of only 0, 1, or 2.
Sort the array in non-decreasing order. The sorting must be done in-place,
without making a copy of the original array.
'''
# first approach: o(2N), space: o(1)
arr=[0,2,1,0,0,2,2,1,1,1,0,2,1,2]
# hash={}

# #storing the count of 0,1,2 in the numsay
# for i in nums:
#     hash[i]=hash.get(i,0)+1

# # replacing 0,1,2 in the same order in the original with respective counts
# idx=0
# for i in [0,1,2]:
#     for _ in range(hash[i]):
#         nums[idx]=i
#         idx+=1
# print(nums)
# if a variable has no use in the body name it as '_'

# OPTIMAL APPROACH 
# DUTCH NATIONAL FLAG ALGORITHM
# Time: o(n), o(1)
mid=low=0
high=len(arr)-1

# Basic idea
# from start to low-1 --> all zeroes
# from low to mid-1 --> all ones
# from mid to high--> unsorted array at some stage, eventually vanishes
# from high+1 to end--> all twoes 

while mid<=high:
    if(arr[mid]==0):
        arr[mid], arr[low]=arr[low], arr[mid]
        low+=1
        mid+=1
    elif(arr[mid]==1):
        mid+=1
    else:
        arr[mid],arr[high]=arr[high], arr[mid]
        high-=1
print(arr) 

# Trying by my method 
 