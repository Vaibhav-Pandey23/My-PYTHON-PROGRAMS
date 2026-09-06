'''
Find the Missing Number
Given an array arr[] of size n-1 with distinct integers in the range
of [1, n]. This array represents a permutation of the integers from 1 to n 
with one element missing. Find the missing element in the array.
'''

arr = [8, 2, 4, 5, 3, 7, 1]
sum_array=0
n=len(arr)+1
total_sum=(n*(n+1))//2
for i in arr:
    sum_array+=i
print(f"Missing element: {total_sum-sum_array}")