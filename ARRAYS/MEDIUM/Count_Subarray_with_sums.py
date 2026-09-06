'''
Problem Statement: Given an array of integers and an integer k, return the
total number of subarrays whose sum equals k. A subarray is a contiguous 
non-empty sequence of elements within an array.
'''
arr=[1,2,3,-3,1,1,1,4,2,-3]
k=3
x=0
count=0
hash={0:1}
for i in range(len(arr)):
    x+=arr[i]
    hash[x]=hash.get(x,0) +1
    count+=hash.get(x-k, 0)
print(count)