'''
Problem Statement: Given an array of integers arr[] and an integer target

Type 1:
return True/False according to whether such a pair is present in the array
having sum=k

Type 2:
return the indices of the such a pair (if present), otherwise (-1,-1)
'''

# Optimal Approach for type 1
# if using hashmaps is not allowed, Time: O(NlogN)
# Space: O(N)

def check1(original,k)-> bool:
    arr=sorted(original)
    left=0
    right=len(arr)-1
    while left<right:
        curr_sum=arr[left]+arr[right]
        if(curr_sum==k):
            return True
        elif(curr_sum<k):
            left+=1
        else:
            right-=1

# Driver's code
if __name__=="__main__":
    original=[3,5,1,2,4]
    k=int(input("Enter the sum"))
    print(check1(original, k))

#Approach-2: Using sets[BEST]
def check2(arr, k):
    hash={}
    for i in range(len(arr)):
        if(k-arr[i] not in hash):
            hash[arr[i]]=i
        else:
            return (hash[k-arr[i]], i)
    return (-1,-1)

if __name__=="__main__":
    original=[3,5,1,2,4]
    k=int(input("Enter the sum"))
    print(check2(original, k))

# learnings: enumerate function, any, dictionary for pairs over tuples 