'''
Problem Statement: Given an integer array nums, rotate the array to the 
left by one.
'''
# brute force approach
arr=[1,2,3,4,5]
dummy=[]
for i in range(1, len(arr)):
    dummy.append(arr[i])
dummy.append(arr[0])
print(dummy)

for i in range(len(arr)-1,0, -1):
    arr[0],arr[i]=arr[i],arr[0]
print(arr)