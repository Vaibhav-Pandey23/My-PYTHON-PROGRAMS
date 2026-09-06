'''
Problem Statement: Given an array containing both positive and negative 
integers, we have to find the length of the longest subarray with the sum 
of all elements equal to zero.
'''
arr = [6, -2, 2, -8, 1, 7, 4, -10] 
hash_dict={0:-1}
n=len(arr)
total=0
ans=0
for i in range(n):
    total+=arr[i]
    arr[i]=total

print(arr)

for i in range(n):
    if(arr[i] not in hash_dict):
        hash_dict[arr[i]]=i
    else:
        if(i-hash_dict[arr[i]]>ans):
            ans=i-hash_dict[arr[i]]
    print(hash_dict)
print(ans)