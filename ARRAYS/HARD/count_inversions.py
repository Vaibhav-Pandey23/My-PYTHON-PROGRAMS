'''
Problem Statement: Given an array of N integers, count the inversion of the array (using merge-sort).
Inversion of an array: for all i & j < size of array, if i < j then you have to find pair (A[i],A[j]) such that A[j] < A[i].
'''
# Algorithm:
# Implement merge sort. Every sorted array has zero inversions, 
# So just while merging the array, just count the elements added from 
# the latter array. Final count would be the correct answer.
arr =[1,2,3,4]
count=0
def merge(arr, low , mid , high):
    temp=[]
    left=low
    right=mid+1
    final_count=0
    temp_count=0
    curr=arr[left]+1
    while left<=mid and right<=high:
        if(arr[left]!=curr):
            final_count+=temp_count

        if(arr[left]<arr[right]):
            temp.append(arr[left])
            curr=arr[left]
            left+=1

        elif(arr[left]==arr[right]):
            temp.append(arr[right])
            right+=1

        else:
            temp.append(arr[right])
            curr=arr[left]
            right+=1
            temp_count+=1
            final_count+=1
    loop_counter=0       
    while left<=mid:
        loop_counter+=1
        temp.append(arr[left])
        left+=1
        if(loop_counter!=1):
            final_count+=temp_count
    while right<=high:
        temp.append(arr[right])
        right+=1
    for i in range(low, high+1):
        arr[i]=temp[i-low]

    return final_count

def merge_sort(arr, low , high):
    global count
    mid=(low+high)//2
    if(low>=high):
        return
    merge_sort(arr, low, mid)
    merge_sort(arr, mid+1, high)
    count=count+merge(arr, low, mid , high)
merge_sort(arr, 0, len(arr)-1)
print(count)