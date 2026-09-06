'''
Write a Program to find the largest element in an array
'''
arr=[1,2,3,1,4,5,6]
l=arr[0]
for i in arr:
    if(l<i):
        l=i
print(l)

print(max(arr))
print()
arr.append()