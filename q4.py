#Task 1
def string_reverse(s):
    if isinstance(s, (str)): #check if s is a string
        return s[::-1]
    else:
        return("s must be a string.")

#Task 2
print(string_reverse("Hello World"))
print(string_reverse("Python"))


    """
    Task 1
    - Create a function that reverses a given string (s).
    - s must be a string.
    - Return the reversed string.
    """
    


# Task 2
# Invoke the function "string_reverse" using the following scenarios:
# - "Hello World"
# - "Python"
