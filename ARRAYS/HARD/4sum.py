'''
Problem Statement: Given an array of N integers, your task is to find 
unique quads that add up to give a target value. In short, you need to 
return an array of all the unique quadruplets [arr[a], arr[b], arr[c], 
arr[d]] such that their sum is equal to a given target.
'''
# Algorithm: 
# 1.You need to define four pointers for getting quadruples. 
# 2.Iterate normally through 2 nested loops, and use the approach for 2 sum
# problem now. 

# Recall for 2 sum approach: 
# 1. Assuming that the array is already sorted 
# 2. we place two pointers first and last, sum them, and check if current sum 
#    is greater/ lesser than target value. Then increment or decrement the two pointers accordingly.  

arr = [1,0,-1,0,-2,2]
arr=sorted(arr)
target = 0
n=len(arr)
for i in range(n-2):
    if(i!=0 and arr[i]==arr[i-1]):
        continue        
    for j in range(i+1, n-1):
        if(j!=i+1 and arr[j]==arr[j-1]):
            continue
        curr_sum=arr[i]+arr[j]
        k=j+1
        l=n-1
        while k<l:
            if(k!=j+1 and arr[k]==arr[k-1]):
                k+=1
                continue

            if(l!=n-1 and arr[l]==arr[l+1]):
                l-=1
                continue

            if(target-curr_sum==arr[k]+arr[l]):
                print(arr[i], arr[j], arr[k], arr[l])
                k+=1
                l-=1
            elif(target-curr_sum>arr[k]+arr[l]):
                k+=1
            else:
                l-=1