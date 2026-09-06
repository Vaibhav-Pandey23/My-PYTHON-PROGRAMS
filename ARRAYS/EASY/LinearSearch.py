'''
Problem Statement: Given an array, and an element num the task is to find 
if num is present in the given array or not. If present print the index of
the element or print -1.
'''
arr=[1,2,3,4,5]
num=int(input("Enter the number to be searched"))
for i in range(len(arr)):
    if(arr[i]==num):
        print(i)
        break
else:
    print(-1)