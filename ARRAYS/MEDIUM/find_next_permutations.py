'''
Problem Statement: Given an array Arr[] of integers, rearrange the numbers
of the given array into the lexicographically next greater permutation of 
numbers.
If such an arrangement is not possible, it must rearrange to the lowest 
possible order (i.e., sorted in ascending order).
'''
arr=[2,1,4,3]
n=len(arr)
for i in range(n-1,0,-1):
    if(arr[i]>arr[i-1]):
        start=i-1
        break
arr[start], arr[n-1]=arr[n-1],arr[start]
arr[start+1], arr[n-1]=arr[n-1], arr[start+1]
for i in range(start+2,n-1):
    if(i>=(start+n)//2):
        break
    arr[i],arr[n-i+start]=arr[n-i+start], arr[i]
print(arr)