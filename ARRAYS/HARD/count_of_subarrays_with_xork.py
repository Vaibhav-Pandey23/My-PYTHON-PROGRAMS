'''
Problem Statement: Given an array of integers A and an integer B. Find the
total number of subarrays having bitwise XOR of all elements equal to k.
'''
arr = [5, 6, 7, 8, 9]
k=5
n=len(arr)
count=0
hash_set={0:1}
curr_xor=0
for i in range(n):
    curr_xor^=arr[i]
    complement=k^curr_xor
    count+=hash_set.get(complement,0)
    hash_set[curr_xor]=hash_set.get(curr_xor, 0)+1
print(count)