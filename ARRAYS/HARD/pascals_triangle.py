'''
Problem Statement: Write a program to generate Pascal's triangle. 
In Pascal’s triangle, each number is the sum of the two numbers directly 
above it as shown in the figure below:
'''
# Approach-1
pascals=[[0,1,0]]
n=5
row=5
col=3
# for i in range(1, n+1):
#     temp=[0]
#     for j in range(len(pascals[i-1])-1):
#         temp.append(pascals[i-1][j]+pascals[i-1][j+1])
#     temp.append(0)
#     pascals.append(temp)
# for i in range(n):
#     for j in range(1, len(pascals[i])-1):
#         print(pascals[i][j], end="  ")
#     print()
# print(pascals[row-1][col])

# Approach 2
def line(n):
    x=1
    den=1
    num=n-1
    for _ in range(n):
        print(x, end="")
        x=int(x*(num/den))
        num-=1
        den+=1
    print()
for i in range(1, n+1):
    line(i)  