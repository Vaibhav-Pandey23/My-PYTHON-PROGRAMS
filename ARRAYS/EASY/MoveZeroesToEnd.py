'''
Problem Statement: You are given an array of integers, your task is to move
all the zeros in the array to the end of the array and move non-negative 
integers to the front by maintaining their order.
'''
#Algorithm: [Two pointer strategy]. First iterate through the array till 
#you get the first zero. Assign first pointer to zero's index and second to 
#next of it. Finally, keep moving the second pointer to next non zero element
#and swap it with first pointer, simultaneously shifting the first one to
#the next element.  
arr=[0,0,5,0, 1,2,0,4,0,0, 4,5,7,0,0]
i=j=0
while arr[i]!=0:
    i+=1
j=i+1
while j<len(arr):
    while j<len(arr) and arr[j]==0 :
        j+=1
    if(j<len(arr)):
        arr[i],arr[j]=arr[j],arr[i]
    i+=1
print(arr)