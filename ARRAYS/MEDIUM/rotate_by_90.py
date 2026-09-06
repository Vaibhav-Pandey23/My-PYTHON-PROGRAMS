'''
Problem Statement: Given an N * N 2D integer matrix, rotate the matrix by 
90 degrees clockwise. The rotation must be done in place, meaning the input
2D matrix must be modified directly..
'''
arr=[[1,2,3,4], [5,6,7,8],[9,10,11,12], [13,14,15,16]]
n=len(arr)
# Transpose of the matrix
for i in range(n):
    for j in range(n):
        if(i==j or i>j):
            continue
        else:
            arr[i][j], arr[j][i]=arr[j][i],arr[i][j]

# mirror image
for i in range(n):
    for j in range(n//2):
        arr[i][j], arr[i][n-1-j]=arr[i][n-1-j], arr[i][j]
print(arr)