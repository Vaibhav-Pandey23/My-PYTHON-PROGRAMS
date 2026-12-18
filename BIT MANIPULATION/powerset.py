'''
Question: Generate power set by bit manipulation.
Iterate from number 1 to 2 to power n. [iteration variable=i]
For each i , select only those numbers from the set whose position is same as the position
of 1's in binary format of i. 
Example: [1,2]
00->[]
01->[1]
10->[2]
11->[1,2]
ALso note that, checking which bits of i are 1 would happen from right. So elements from the list will be extracted accordingly from the left.
like for 01-> it is [1], not [2].
'''
class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        n=len(nums)
        ans=[]
        for i in range(2**n):
            temp=[]
            for j in range(n):
                if (1<<j) & i:
                    temp.append(nums[j])
            ans.append(temp)
        return ans



            




        
        