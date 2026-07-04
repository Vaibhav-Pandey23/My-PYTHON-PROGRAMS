'''
QUESTION: Sparse Matrix Multiplication: Represent two large matrices
where most elements are zero using a coordinate dictionary format 
{(row, col): value} and multiply them efficiently.
'''

import sys
print("Enter the rows and columns of the matrices, separated by spaces")
size_1=input("")
size_2=input("")
if(size_1.split()[1]!=size_2.split()[0]):
    print("invalid sizes of matrices")
    sys.exit()

matrix_1={}
matrix_2={}
result_matrix={}

print("Enter coordinates of indexes of matrix 1, having non zero value, and then the value itself separated by spaces")
print("enter 'exit' when matrix 1 is done")
while True:
    s=input("")
    if(s=='exit'):
        break
    else:
        l=s.split()
        matrix_1[(int(l[0]), int(l[1]))]=int(l[2])


print("Enter the corresponding info for matrix 2, 'exit' when its done")
while True:
    s=input("")
    if(s=='exit'):
        break
    else:
        l=s.split()
        matrix_2[(int(l[0]), int(l[1]))]=int(l[2])

# Main logic
# elements gets multiplied only if first column= second's row
# Moreover, index of the result=(first row, second's column)
for indexes_1 in matrix_1:
    for indexes_2 in matrix_2:
        result_index=(indexes_1[0], indexes_2[1])
        if(indexes_1[1]==indexes_2[0]):
            result_matrix[result_index]=result_matrix.get(result_index,0)+ matrix_1[indexes_1]*matrix_2[indexes_2]

print(result_matrix)