'''
QUESTION: print Power set of the original set 
'''
from itertools import combinations
original_set=set()
power_set={()}
print("Enter the numbers and exit, when completed")
while True:
    s=input("")
    if(s=='exit'):
        break
    original_set.add(int(s))

# taking every number of combinations, and adding them to power set 
for i in range(1, len(original_set)+1):
    power_set.update((combinations(original_set, i)))
print(power_set)