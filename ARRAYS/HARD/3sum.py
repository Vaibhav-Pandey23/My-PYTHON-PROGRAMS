'''
Problem Statement: Given an array of N integers, your task is to find 
unique triplets that add up to give a curr_sum of zero. In short, you need to 
return an array of all the unique triplets [arr[a], arr[b], arr[c]] such 
that i!=j, j!=k, k!=i, and their curr_sum is equal to zero.
'''
# Optimal solution
# Time: o(n^2 + n log n)
# space: o(1)
arr = [-4, -3, -1, 0, 1, 2, 3, 4]
n=len(arr)
for i in range(n-1):
    if(i!=0 and arr[i]==arr[i-1]):
        continue
    j=i+1
    k=n-1
    while j<k:
        curr_sum=arr[j]+arr[k]+arr[i]
        if(j!=i+1 and arr[j]==arr[j-1]):
            j+=1
            continue
        if(k!=n-1 and arr[k]==arr[k+1]):
            k-=1
            continue

        if(curr_sum>0):
            k-=1
        elif(curr_sum<0):
            j+=1
        else:
            print(arr[i], arr[j], arr[k])
            k-=1
            j+=1