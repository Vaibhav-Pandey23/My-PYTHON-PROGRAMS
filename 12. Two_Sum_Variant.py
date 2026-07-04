'''
QUESTION: Two-Sum Variant (All Pairs): Given an array of integers
and a target sum, find all unique pairs that sum up to that target
without duplicate pairs. Optimize to O(N) using sets/dicts.
'''
from itertools import combinations
l=[1,2,2,3,3,4,5,5,5,5,55,0,2,4,4,4,2]
target_sum=6
p=combinations(l,2)
correct_pairs=[]

for pairs in p:
    if(pairs[0]+pairs[1]==target_sum):

        # sorted to prevent same pair in reverse order in final set
        # checking if the pair already exists in final set 
        if(tuple(sorted(pairs)) not in correct_pairs):
            correct_pairs.append(tuple(sorted(pairs)))

print(correct_pairs)