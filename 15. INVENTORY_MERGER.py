'''
QUESTION: Inventory Merger: Given multiple dictionaries representing
warehouse stock (item: quantity), merge them. If an item's quantity
drops to zero or below, purge it from the collection entirely.
'''
import json
user_input=input("Enter the list of dictionaries, having items with their count ,in json format")
temp_dict={}
try:
    warehouses=json.loads(user_input) 

except json.JSONDecodeError:
    print("invalid format")

for warehouse in warehouses:
    for item in warehouse:
        temp_dict[item]=temp_dict.get(item,0)+ warehouse[item]

temp_dict={key:value for key, value in temp_dict.items() if value>0}
print(temp_dict)