library=[]

def add_books():
    book = input("Enter book name : ");
    library.append(book)
    print(f"'{book}' has been added !")

def issue_book():
    book = input("Enter a book name to issue : ")
    if book in library:
        library.remove(book)
        print(f"'{book}' has been issued!")
    else:
        print("Book not found")

def return_book():
    book= input("Enter a book name to return ")
    library.append(book)
    print(f"'{book}' this book has been returned! ")

def show_books():
    if not library:
        print("library is empty!")
    else:
        print("list of the books ")
        idx = 1
        for book in library:
            print(f"{idx}. {book}")    
            idx += 1

        print()

while(True):
    print("......Library management system.......")
    print("1. ADD BOOK")
    print("2. ISSUE A BOOK")
    print("3. RETURN A BOOK")
    print("4. SHOW BOOKS")
    choice=int(input("Enter a number between (1-4) : "))
    if choice==1:
        add_books()
    elif choice==2:
        issue_book()
    elif choice==3:
        return_book()
    elif choice==4:
        show_books()
    else :
        print("Invalid option!")
