'''
Return the longest subarray with a sum of K(positive)
'''
k=int(input("Enter the sum"))
arr=[5,5,10]
# sum=arr[0]
# max=0
# right=left=0
# while right<len(arr):
#     while right<len(arr):
#         if(sum==k):
#             if((right-left+1)>max):
#                 max=right-left+1
#                 break
#         elif(sum>k):
#             break
#         right+=1
#         if(right>=len(arr)):
#             break
#         sum+=arr[right]

#     while left<=right:
#         if(sum==k):
#             if((right-left+1)>max):
#                 max=right-left+1
#                 sum-=arr[left]
#                 left+=1
#                 break
#         elif(sum<k):
#             break
#         sum-=arr[left]
#         left+=1
# print(max)
