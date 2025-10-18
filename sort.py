# now, we need to define the sort helper function
def sorting(item):
    # we return the items sorted by the "count" key
    return item["count"]

# we define a function that takes a dictionary
def sort_dict(dict):
    # we create an empty new dictionary
    new_dict = {}
    # we create an empty new list
    new_list = []
    # we have to loop through the dictionary key - value pairs
    for key, value in dict.items():
        # we check if the item in the dictionary is actually a letter/character, not a symbol or empty space
        if key.isalpha():
            # we separate them into 2 different keys and corresponding values, where "key" is the first key, and will have a key and value, 
            # and "value" is the second key which will have a key and value.
            # we create a fresh dictionary for each character, then append it to the list
            # "char" - is character ||| "count" - is the number of times the character appears
            new_dict = {"char": key, "count": value}
            # next, we need to add the new "item" consisting of 2 key-value pairs to the list
            new_list.append(new_dict)
    # now we have to sort the list by the "count" value from highest to lowest, so we need an argument called reverse=True
    # and "key" argument is used to define by what we should sort (in this case the key will be key=sorting, the function we defined up above)
    new_list.sort(reverse=True, key=sorting)
    # we return the new list
    return new_list