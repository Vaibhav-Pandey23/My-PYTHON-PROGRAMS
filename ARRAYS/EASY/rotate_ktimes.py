'''
Problem Statement: Given an array of integers, rotating array of elements 
by k elements either left or right.
'''
#algorithm: 
arr=[]
def revers(arr,low,high):
    while low<high:
        arr[low], arr[high]=arr[high], arr[low]
        low+=1
        high-=1

k=int(input("Enter how many element to shift"))
dir=input("Enter the direction of shifting: 'l' for lef and 'r' for right")
k=k%len(arr)
if(len(arr)==0 or len(arr)==1):
    pass
elif(dir=='l'):
    revers(arr,0,k-1)
    revers(arr, k, len(arr)-1)
    revers(arr, 0, len(arr)-1)

elif(dir=='r'):
    revers(arr, 0, len(arr)-1-k)
    revers(arr, len(arr)-k, len(arr)-1)
    revers(arr, 0, len(arr)-1)
else:
    print("Invalid directionn")
print(arr)
#Time Complexity: O(n)
#Space Complexity: O(1)