'''
QUESTION: Dictionary Flattener: Convert a deeply nested dictionary
into a flat dictionary where keys are separated by dots
(e.g., {'a': {'b': 1}} becomes {'a.b': 1}). 
'''
original_dict = {
    "name": "Alice",
    "address": {
        "city": "Wonderland",
        "zip": "12345"
    },
    "job": {
        "title": "Engineer",
        "skills": {
            "primary": "Python",
            "secondary": {"primo-secondary":"html","sec-secondary":"css"}
        }
    }
}

# Using recursion
def flatten(temp_dict):
    result_dict={}

    # code for flattening the temp_dict to one level at a time
    for i in temp_dict.items():

        # checks if type(value) = dict, which means it is to be flattened
        if(isinstance(i[1], dict)):
            for j in i[1].items():
                result_dict[f"{i[0]}.{j[0]}"]=j[1]
        else:
            result_dict[i[0]]=i[1]

    #it checks if any dictionary is left as a value, in original dictionary
    #if not, then bob is your uncle!
    if(not any(isinstance(v, dict) for v in result_dict.values())):
        return result_dict
    return flatten(result_dict)

print(flatten(original_dict))