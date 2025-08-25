#Task 1
def swap(x, y):
  if isinstance(x, (int, float)) and isinstance(y, (int,float)): #check if x and y are numeric
    return(y, x)
  else:
    return -1

#Task 2
print(swap("Apple",10))
print(swap(9,17))


    """
    Task 1
    - Create a function that would swap the value of x and y using only x and y as variables.
    - x and y must be numeric.
    - Return -1 if x and y is not numeric, and
    - print the swapped values if both x and y are numeric.
    """

# Task 2
# Invoke the function "swap" using the following scenarios:
# - "Apple", 10
# - 9, 17
