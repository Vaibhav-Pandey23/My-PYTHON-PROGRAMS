'''
Problem Statement: Given an integer array nums of size n, return the majority element of the array.
The majority element of an array is an element that appears more than n/2 
times in the array. The array is guaranteed to have a majority element.
'''
# First approach
# Time: o(3/2 N) or o(n), space: o(n)
arr=[1,2,1,1,1,3,4]
n=len(arr)
hash={}
for i in range(len(arr)):
    x=arr.pop()
    hash[x]=hash.get(x,0)+1
    if(hash[x]>n/2):
        print(x)
        break


# Note that space complexity is only the peak auxillary memory that you 
# create during the execution of the program. Like here, although the final
# total memory has reduced to n/2 but still the complexity if o(n)
# While using any other data structure, check if it is possible to solve 
# the problem without completely traversing the list 
  
    
# SECOND APPROACH(Brute Force)
# time: o(n^2), space: o(1)
for i in range(len(arr)):
    counter=0
    for j in range(len(arr)):
        if(arr[i]==arr[j]):
            counter+=1
    if(counter>len(arr)/2):
        print(arr[i])
        break

# Optimal approach
counter=0
curr_ele=arr[0]
for i in range(len(arr)):
    if(arr[i]==curr_ele):
        counter+=1
    elif(counter==1):
        curr_ele=arr[i]
    else:
        counter-=1
print(curr_ele)