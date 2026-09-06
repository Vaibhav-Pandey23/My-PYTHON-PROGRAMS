'''
Find the Maximum subarray product in an array containing positive, negative
and maybe zero.
'''
# Algorithm: Maximum subarray product of an array not containing zero, is 
# either from start towards right or from end towards left, in other words
# prefix or suffix product. 
# FEEL: every subarray you think in between will be a subarray of a prefix
arr = [1,2,-3,4,0,3,4,-7,3,2,0,5,2,-3,-1]
prefix, suffix=1,1
n=len(arr)
premax, sufmax=float('-inf'), float('-inf')
for i in range(n):
    if(arr[i]!=0):
        prefix*=arr[i]
        if(prefix> premax):
            premax=prefix
    else:
        prefix=1
    if(arr[n-1-i]!=0):
        suffix*=arr[n-1-i]
        if(suffix>sufmax):
            sufmax=suffix
    else:
        suffix=1
print(int(max(premax, sufmax)))