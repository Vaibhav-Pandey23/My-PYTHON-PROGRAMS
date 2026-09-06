'''
Problem Statement: Given a matrix if an element in the matrix is 0 then you
will have to set its entire column and row to 0 and then return the matrix.
'''
arr=[[1,1,1,1],[1,1,1,1],[1,0,1,0]]
n=len(arr)
m=len(arr[0])
flag_row1=flag_col1=True
# for the first row
for i in range(m):
    if arr[0][i]==0:
        flag_row1=False
        break

# for the first column
for i in range(n):
    if arr[i][0]==0:
        flag_col1=False
        break

# marking the first row and column as indicator of rows and columns containing zeroes
for i in range(1,n):
    for j in range(1, m):
        if(arr[i][j]==0):
            arr[0][j]=0
            arr[i][0]=0

# filling the correct columns with zeroes
for j in range(m):
    if arr[0][j]==0:
        for k in range(1,n):
            arr[k][j]=0

# filling the correct rows with zeroes 
for i in range(n):
    if arr[i][0]==0:
        arr[i]=[0]*m

# filling back the first row
if(flag_row1==False):
    arr[0]=[0]*m

# filling back the first column
if(flag_col1==False):
    for i in range(n):
        arr[i][0]=0
9
print(arr)
# Note: If ever you want to track all the elements of the matrix, try 
# to store it in first row and first column the data 