'''
QUESTION :Frequency Sort: Sort elements of a list based on the frequency 
of their occurrence in descending order. If frequencies match, sort by
the element's value.
'''
from collections import Counter
original_list=[1,2,2,4,4,1,4,4,5,5,2]
frq=Counter(original_list) # creates a dict type with frq of all of the elements of the list 
new_list=sorted(original_list, key=lambda x:(frq[x], x), reverse=True)
print(new_list)