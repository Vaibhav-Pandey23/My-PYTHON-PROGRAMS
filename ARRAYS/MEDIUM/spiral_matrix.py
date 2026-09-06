'''
Problem Statement: Given a Matrix, print the given matrix in spiral order.
'''
arr=[[1,2,3,4], [5,6,7,8],[9,10,11,12], [13,14,15,16]]
n=len(arr)
for count in range(n//2):
    #first row
    for j in range(0+count,n-1-count):
        print(arr[count][j])
    
    #last column
    for i in range(count, n-1-count):
        print(arr[i][n-1-count])
    
    #last row
    for j in range(n-1-count,count,-1):
        print(arr[n-1-count][j])
    
    #first column
    for i in range(n-1-count, count, -1):
        print(arr[i][count])
