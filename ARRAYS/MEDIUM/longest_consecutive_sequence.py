'''
Return the length of the longest consecutive sequence in the array
'''
# optimal approach
nums=[1,2,3,4,5]
arr=set(nums)
n=len(nums)
ans=0

for x in nums:
    length=1
    if(x not in arr):
        continue
    arr.remove(x)   
    #checking for sequence above that number
    for j in range(x+1,x+n):
        if(j in arr):
            length+=1
            arr.remove(j)
        else:
            break
    
    #checking for sequence below that number
    for j in range(x-1, x-n,-1):
        if(j in arr):
            length+=1
            arr.remove(j)
        else:
            break
    
    if(length>ans):
        ans=length
print(ans)