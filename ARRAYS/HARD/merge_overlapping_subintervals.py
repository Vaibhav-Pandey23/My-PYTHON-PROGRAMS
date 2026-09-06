'''
Problem Statement: Given an array of intervals where intervals[i] = 
[starti, endi], merge all overlapping intervals and return an array of the 
non-overlapping intervals that cover all the intervals in the input.
'''
intervals=[[1,6],[1,4],[11,13],[4,9],[15,18]]
intervals.sort(key=lambda x: x[0])  
n=len(intervals)
merged_array=[intervals[0]]
curr=intervals[0]
for i in range(1,n):
    temp=intervals[i]
    if(temp[1]<=curr[1]):
        continue
    elif(temp[0]<=curr[1]):
        curr[1]=temp[1]
    else:
        merged_array.append(temp)
        curr=temp
print(merged_array)