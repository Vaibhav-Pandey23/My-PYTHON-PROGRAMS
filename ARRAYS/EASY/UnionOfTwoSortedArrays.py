'''
Problem Statement: Given two sorted arrays, arr1, and arr2 of size n and m.
Find the union of two sorted arrays.

Algorithm: 
1.Like merge sort, just have two simple pointers i,j for the original arrays.
2.add elements to union in increasing order by comparing the current elements
  of both the arrays. 
3.for common elements take care to add only once.(by incrementing the pointer
  of other array too)
4.once the one array is completed, run two separate loops 
  for printing the remaining elements of both the arrays.  
'''
arr1=[1,2,3,4,9,10]
arr2=[3,4,5,6]
n=len(arr1)
m=len(arr2)
union=[]
i=j=0

while i<n and j<m:

   while i<n and arr1[i]<=arr2[j]:
      union.append(arr1[i])
      if(arr1[i]==arr2[j]):
         j+=1
      i+=1
   
   if(i==n or j==m):
      break

   while j<m and arr2[j]<=arr1[i]:
      union.append(arr2[j])
      if(arr1[i]==arr2[j]):
         i+=1
      j+=1

#adding left over elements(if any) of array 1
while i<n:
   union.append(arr1[i])
   i+=1

#adding left over elements(if any) of array 2
while j<m:
   union.append(arr2[j])
   j+=1

print(union)

# PYTHONIC APPROACH
# a=set(arr1)
# b=set(arr2)
# union=a.union(b)
# print(union)