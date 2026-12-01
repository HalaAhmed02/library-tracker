users_list={}

def borrow_book(user_name,book_title):
     user_name = user_name.strip().title()
     if user_name not in users_list:
        users_list[user_name] = []   
     if book_title in users_list[user_name]:
      raise ValueError(f"{user_name} already borrowed {book_title}")
     users_list[user_name].append(book_title)
     return users_list
   
   
def save_data(filename):
    with open(filename, 'w') as file:
        for user, books in users_list.items():
            file.write(f"{user}: {', '.join(books)}\n")
            

def load_data(filename):
    try:
        with open(filename, 'r') as file:
            for line in file:
                line = line.strip()
                if line:
                    user, books = line.split(": ")
                    users_list[user] = books.split(", ")
    except FileNotFoundError:
        pass
    