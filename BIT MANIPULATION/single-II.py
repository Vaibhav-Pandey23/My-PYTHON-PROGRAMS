# Ques. Given an integer array nums where every element appears three times except for one, which appears exactly once. Find 
# the single element and return it.
# You can take mod 3 of count of numbers having a particular bit set from 0 to 31 each. For each bit ,the number appearing
# 3 times would contribute to count [of having that bit set] 3 times, thus having no effect in mod 3. Only bits giving count
# %3 non zero would be set bits of unique number[ans]. Thus u can construct the answer 

class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        ans=0
        for i in range(32):
            count=0
            for j in range(len(nums)):
                if (1<<i & nums[j]):
                    count+=1
            ans+=(count%3)*(2**i)
            if ans>=(2**31):
                ans-=(2**32)
        return ans
            
