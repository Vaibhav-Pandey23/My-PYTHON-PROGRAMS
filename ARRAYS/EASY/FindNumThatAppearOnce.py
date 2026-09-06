'''
Program to return the element in an array that appear once.... other appearing
twice in the array
'''
arr=[1,1,2,2,3,4,4,5,5]
# xor=0
# for i in arr:
#     xor^=i
# print(xor)

# SECOND APPROACH
hash={}
for i in arr:
    hash[i]=hash.get(i,0)+1
for i in hash:
    if(hash[i]==1):
        print(i)
        break

# THIRD APPROACH
counter=0
for i in arr:
    for j in arr:
        if(j==i):
            counter+=1
    if(counter==1):
        print(i)
        break
    counter=0