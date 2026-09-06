'''
Problem Statement: Coun the nuumber of reverse pairs in a given array.
A reverse pair is (i <j) and (arr[i]>2*arr[j]). 
'''
# using merge sort algorithm
arr=[-1,2.5,11, 13,5, 8,9,2.7,7, 3, 9]
final_ans=0
def desi_merge(arr, low , mid, high):
    count=0
    left=low
    right=mid+1
    temp=[]
    while left<=mid and right<=high:
        if(arr[left]>2*arr[right]):
            count+=(mid-left+1)
            temp.append(arr[right])
            right+=1

        elif(arr[left]<2*arr[right]):
            temp.append(arr[left])
            left+=1

        else:
            temp.append(arr[right])
            temp.append(arr[left])
            count+=(mid-left)
            right+=1
            left+=1
    while left<=mid:
        temp.append(arr[left])
        left+=1
    while right<=high:
        temp.append(arr[right])
        right+=1
    
    for i in range(low, high+1):
        arr[i]=temp[i-low]
    return count

def merge_sort(arr, low , high):
    global final_ans
    mid=(low+high)//2
    if low>=high:
        return 
    merge_sort(arr, low, mid)
    merge_sort(arr, mid+1, high)
    final_ans += desi_merge(arr, low, mid , high)
    return final_ans
print(merge_sort(arr, 0, len(arr)-1))
print(arr)