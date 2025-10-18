from stats import word_count
from book_text import get_book_text
from stats import letter_count
from stats import sorted_list
from sort import sort_dict

import sys

def main():
    
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    
    else:
        book_path = sys.argv[1]
        contents = get_book_text(book_path)
        num_words = word_count(contents)
        letters = letter_count(contents)
        # original assigment function I created
        list = sorted_list(letters)
        # my new function that does the same job, but I wanted to be sure I learned and knew what it was doing
        # list = sort_dict(letters)
        print("============ BOOKBOT ============")
        print(f"Analyzing book found at {book_path}")
        print("----------- Word Count ----------")
        print(num_words)
        print("--------- Character Count -------")
        for item in list:
            print(f"{item["char"]}: {item["num"]}")
        print("============= END ===============")

    

main()