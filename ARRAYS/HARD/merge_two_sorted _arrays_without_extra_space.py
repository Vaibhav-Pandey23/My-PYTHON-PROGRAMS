'''
Problem Statement: Given two sorted integer arrays nums1 and nums2, merge 
both the arrays into a single array sorted in non-decreasing order.
The final sorted array should be stored inside the array nums1 and it 
should be done in-place.
Array nums1 has a length of m + n, where the first m elements denote the 
elements of nums1 and rest are 0s whereas nums2 has a length of n.
'''

# Follow-up Problem
# Given two arrays of length m and n , and sequentially storing the element in non decreasing
# order. First in array 1, then in array 2. 

import math
# Solution for problem 1
nums1 = [-5, -2, 4, 5, 0, 0, 0]
nums2 = [-3, 1, 8]
n=len(nums2)
m=len(nums1)-len(nums2)
i=m-1
j=n-1
k=m+n-1

while i>=0 and j>=0:
    nums1[k]=max(nums1[i], nums2[j])
    if(nums1[k]==nums1[i]):
        i-=1
    elif(nums1[k]==nums2[j]):
        j-=1
    k-=1
if(j>=0):
    while j>=0:
        nums1[k]=nums2[j]
        j-=1
print(nums1)

# solution 1 for follow up problem
last=m-1
start=0
while last>=0 and start<n:
    if(nums1[last]>nums2[start]):
        nums1[last], nums2[start]= nums2[start], nums1[last]
    else:
        break
nums2.sort()
temp=0
for i in range(m, m+n):
    nums1[i]=nums2[temp]
    temp+=1
nums1.sort()
print(nums1)

# solution 2 for follow up problem 
# Gap method: evolved from shell sort technique
# algorithm: I simply sorted the entire array by reducing the gap, starting 
# from len(arr)/2. For each gap, I kept checking if arr[left]> arr[right],
# then I swapped them. Kept doing on this, gap became one. 
 
temp=0
for i in range(m, m+n):
    nums1[i]=nums2[temp]
    temp+=1

gap=math.ceil((m+n)/2)
while True:
    left=0
    right=gap  
    while right<len(nums1):
        if(nums1[left]>nums1[right]):
            nums1[left], nums1[right]=nums1[right], nums1[left]
        left+=1
        right+=1

    if(gap==1):
        break
    else:
        gap=math.ceil(gap/2)
print(nums1)