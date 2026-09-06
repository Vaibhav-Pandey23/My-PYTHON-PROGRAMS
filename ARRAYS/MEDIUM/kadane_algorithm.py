'''
Problem Statement: Given an integer array nums, find the subarray with the
largest sum and return the sum of the elements present in that subarray.

A subarray is a contiguous non-empty sequence of elements within an array.
'''
# Optimal approach: Kadane's algorithm
# Time: o(n), space=o(1)
arr=[8, -12, 9, -2, 4, -8,6, 3, -1,5 ,-15,7]
# arr=[-3,-2,-4,-5]
# arr=[]
def maximum():
    global arr
    if not arr:
        return 0
    max_sum=arr[0]
    curr_sum=arr[0]
    left=right=0
    for i in range(1,len(arr)):
        if(curr_sum>max_sum):
            max_sum=curr_sum
            right=i-1
        if(curr_sum<0):
            if():
                left=i
            curr_sum=0
        curr_sum+=arr[i]
    return max_sum
print(maximum())