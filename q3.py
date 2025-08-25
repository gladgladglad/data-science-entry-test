#Task 1
def update_dictionary(dct, key, value):
    if isinstance(dct, (dict)): #check if dct is a dictionary
        if key in dct:
            print(f"Key:{key}, Original Value:{dct[key]}") #print out original value if key exists
    
        dct[key] = value 
        return(dct)
    else: 
        return("dct must be a dictionary.")

#Task 2
print(update_dictionary({}, "name", "Alice"))
print(update_dictionary({"age": 25}, "age", 26))

    """
    Task 1
    - Create a function that updates a dictionary (dct) with a new key-value pair.
    - If the key already exists in dct, print the original value, then update its value.
    - Return the updated dictionary.
    """
    


# Task 2
# Invoke the function "update_dictionary" using the following scenarios:
# - {}, "name", "Alice"
# - {"age": 25}, "age", 26
