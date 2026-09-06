'''
Write a program to check if an array is already sorted.
'''
# best approach
arr=[1]
n=len(arr)
if(n==0 or n==1):
    print("True")
else:
    for i in range(n-1):
        if(arr[i]>arr[i+1]):
            print("false")
            break
    else:
        print("true")

# brute force approach
if(arr==sorted(arr)):
    print("True")
else:
    print("False")

