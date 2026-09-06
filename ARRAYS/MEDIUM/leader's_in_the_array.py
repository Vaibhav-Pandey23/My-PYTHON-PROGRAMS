'''
Problem Statement: Find the leaders in the array
'''
# Optimal solution: 
arr = [10, 22, 12, 3, 0, 6]   
temp=arr[len(arr)-1]
result_list=[]
for i in range(len(arr)-1, -1,-1):
    if(arr[i]>=temp):
        result_list.append()
        temp=arr[i]