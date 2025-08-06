#2
book_list = ["Goosebumps ", "Harry Potter ",'Hobit'] 
requested_book = input("Enter the name of the book: ").title()

if requested_book in book_list:
    book_list.remove(requested_book)  
    print(f"{requested_book} has been removed from the library.")
else:
    print(f"{requested_book} not found.")

print("Final list of books:", book_list)