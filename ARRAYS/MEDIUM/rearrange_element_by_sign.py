'''
Problem Statement: There’s an array ‘A’ of size ‘N’ with an equal number of
positive and negative elements. Without altering the relative order of
positive and negative elements, you must return an array of alternately 
positive and negative values.
'''
arr= [-1,-2,-3,-4,1,2,3,4]
pos=neg=arr[0]
pi=ni=0
# note that pi stores negative numbers
# ni stores positive numbers eventually
# two things contradict: first that I dont want to run two prior loops
# but if i wont do that, 
# arr[idx]=pos
# for i in range this statement would be incorrect because if first element
# is negative tab kya

for idx in range(len(arr)):
    if(idx%2==0):
        for i in range(pi, len(arr)): 
            if(arr[i]>0):
                pos=arr[i]
                pi=i+1
                break
        print(pos, end=" ")
    else:
        for i in range(ni, len(arr)):
            if(arr[i]<0):
                neg=arr[i]
                ni=i+1
                break
        print(neg, end=" ")