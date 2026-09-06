'''
Problem Statement: You are given an array of prices where prices[i] is the
price of a given stock on an ith day. You want to maximize your profit by
choosing a single day to buy one stock and choosing a different day in 
the future to sell that stock. Return the maximum profit you can achieve
from this transaction. If you cannot achieve any profit, return 0.
'''
# Optimal solution: Time: O(n), space: o(1)
arr = [10, 15, 12, 18]
def stock_profit(arr):
    if not arr:
        return 0
    i=0
    profit=0
    for j in range (1,len(arr)):
        if arr[j]>arr[i] :
            if arr[j]-arr[i]>profit :
                profit=arr[j]-arr[i]
        if arr[j]<arr[i] :
            i=j
    return profit
print(stock_profit(arr))


