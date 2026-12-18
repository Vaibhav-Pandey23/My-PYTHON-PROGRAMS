# Standard solution. gcd(a,b)=gcd(a, b%a)
x,y=map(int , input("Enter two numbers").split())
while x>0:
    y,x=x,y%x
print(y)

# import math
# def GCD( n1, n2):
#     for i in range(1, int(math.sqrt(n1))+1):
#         if n1%i==0:
#             if n2%(n1//i)==0:
#                 return n1//i

#     for i in range(int(math.sqrt(n1)), 0, -1):
#         if n1%i==0 and n2%i==0:
#             return i
# print(GCD(54, 27))