# Program to find all the pairs in the list summing up to given target sum
l=[1,3,3,2,4,2,5,4,4,2,4,1,]
target_sum=int(input("Enter the sum"))
temp_list=[]
pair=[]
for i in range(len(l)-1) :# to put up all the pairs making the sum
    for j in range(i+1, len(l)):
        pair=[l[i],l[j]]
        if(l[i]+l[j]==target_sum):
            temp_list.append(pair)

print(temp_list)

#  to check the uniquness of the list 
#  if element at i==j or reverse of that at j , then add if not present
#   in the result list already
#  if i!=j , then check both if already present , else add them

result_list=[]
for i in temp_list:
    rev_pair=i[::-1]
    if rev_pair not in result_list and i not in result_list:
        result_list.append(i)


print(result_list)