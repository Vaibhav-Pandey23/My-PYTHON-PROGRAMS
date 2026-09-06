'''
PROBLEM: FIND THE LONGEST SUBARRAY WITH SUM=ZERO.
'''
original=[9,-3,3,-1,6,-5,-9,6]
hash={}
sum=0
max=0
for i in range(len(original)):
    sum+=original[i]
    if(sum==0):
        max=i+1
    elif(sum not in hash):
        hash[sum]=i
    else:
        if(max<(i-hash[sum])):
            max=i-hash[sum]
print(hash)
print(max)
#LEARNINGS: O(2N)<O(N).....PRACTICALLY
#VARIABLE NAMES
#FUNCTION ME TYPES SPECIFY