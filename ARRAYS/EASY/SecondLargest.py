'''
Write a program to find the second largest element in an array.
'''
# BEST APPROACH
arr=[1,2,4,5,8,2,1,-1,5]
# for i in range(2):
#     for j in range(0, len(arr)-1-i):
#         if(arr[j]>arr[j+1]):
#             arr[j], arr[j+1]=arr[j+1],arr[j]
# print(arr[len(arr)-2])

#BETTER APPROACH
#ALGO: FIRST FIND THE LARGESET AND THEN THE SECOND LARGEST
l=arr[0] 
for i in arr:
    if(i>l):
        l=i
sl=arr[0]
for i in arr:
    if(i!=l):
        if(sl<i):
            sl=i
print(sl)