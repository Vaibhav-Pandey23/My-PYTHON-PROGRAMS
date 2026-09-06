'''
Problem Statement: Given an array that contains only 1 and 0 return the
count of maximum consecutive ones in the array..
'''
# Time: o(n), space=o(1)
arr = [1,1,1,0,1,1,1]
counter=0
max=0
for i in arr:
    if(i==0):
        if(counter>max):
            max=counter
        counter=0
    elif(i==1):
        counter+=1
    else:
        print("Invalid array")
        break
else:
    if(len(arr)!=0 and arr[len(arr)-1]==1):
        if(counter>max):
            max=counter
    print(max)