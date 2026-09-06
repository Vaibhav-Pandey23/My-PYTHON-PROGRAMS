'''
Given an integer array sorted in non-decreasing order, 
remove the duplicates in place such that each unique element appears only 
once. The relative order of the elements should be kept the same.

'''
#Algorithm: Two pointer strategy, one for iterating through the loop, and 
#second for updating the starting elements of the array by unique ones only.
arr=[1,2,3,4,4,5,5,5,5,6,7,7,7,8,9,9,9,9,9,9,9,9,9,9,9]
if(len(arr)==0 or len(arr)==1):
    print(arr)
else:
    current_value=arr[0]
    index=1
    for i in range(1, len(arr)):
        if(arr[i]==current_value):
            continue
        arr[index]=arr[i]
        index+=1
        current_value=arr[i]
    print(arr)