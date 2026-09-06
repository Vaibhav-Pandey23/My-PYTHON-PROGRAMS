'''
Problem Statement: Given an integer array nums of size n. Return all
elements which appear more than n/3 times in the array. The output can be
returned in any order.
'''
# Intution behind the solution:
# 1. If two elements are already existing then, having the current element
# different from them is harmful for their frequency. 
# 2. If only one element has non zero count, then having the current element
# different from it , maybe the second answer. 
# 3. Clutch point-> It may happen that, only one element's count is currently
# non zero, and the same element appears as the current element, then you may 
# instead of incrementing the count of element 2, you assign second element also
# as same. ---> NOT TO REMEMBER OBVIOUSLY
# 4. Both the element are of same importance
arr=[]
ele1=ele2=arr[0]
count1=count2=0
for i in range(len(arr)):
    if(count1==0 and arr[i]!=ele2):
        ele1=arr[i]
        count1+=1
    elif(count2==0 and arr[i]!=ele1):
        ele2=arr[i]
        count2+=1
    elif(arr[i]==ele1):
        count1+=1
    elif(arr[i]==ele2):
        count2+=1
    else:
        count1-=1
        count2-=1

count1=0
count2=0
for i in range(len(arr)):
    if(arr[i]==ele1):
        count1+=1
        if(count1>len(arr)//3):
            print(ele1)
    elif(arr[i]==ele2):
        count2+=1
        if(count2>len(arr)//3):
            print(ele2)