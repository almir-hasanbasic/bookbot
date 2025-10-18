def word_count(text):
    count = 0
    words = text.split()
    for word in words:
        count +=1
    return f"Found {count} total words"

def letter_count(text):
    # I create an empty dictionary
    my_dict = {}
    # I force everything into lowercase
    lowered = text.lower()
    # I loop through each character in text
    for letter in lowered:
        # if the character (key) already exists in the dictionary, increase it's count (value) by 1
        if letter in my_dict:
            my_dict[letter] += 1
        # otherwise, initiate the character at 1    
        else:
            my_dict[letter] = 1
    # return the dictionary        
    return my_dict

# so the list i returned was not sorted, next we need to sort the list by defining a new sort helper function
def sort_on(item):
    # the "num" means that we're telling Python "Hey, when comparing these dictionaries to sort them, compare their "num" values."
    return item["num"]

# I define the function and make it take a dictionary as input
def sorted_list(dict):
    #I create an empty list
    new_list = []
    #I create an empy dictionary
    new_dict = {}
    # next, I loop through the key and value of the provided dictionary
    for key, value in dict.items():
        if key.isalpha():
            # populate the empty new_dict
            new_dict = {"char": key, "num": value}
            # add it to the empty list
            new_list.append(new_dict)
    #next, use the sort helper function to sort the list, reverse argument means that we should sort the list from highest to lowest
    new_list.sort(reverse=True, key=sort_on)
    #return the new list
    return new_list





            
