from library import load_data, borrow_book, save_data

try:
 load_data("library.txt")
 borrow_book("Hala", "Harry Potter")
 borrow_book("Marwa", "Physecology of Money")
 borrow_book("Hala", "Realistic Happiness")
 save_data("library.txt")
except ValueError :
    print("Error: User has already borrowed this book.")
    