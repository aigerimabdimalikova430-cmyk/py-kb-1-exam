from movies import add_movie, show_movies, delete_movie
from halls import add_halls, show_halls


while True:
    print("1. Add Movie")
    print("2. Show Movies")
    print("3. Delete Movie")
    print("4. Add Halls")
    print("5. Show Halls")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_movie()
    elif choice == "2":
        show_movies()
    elif choice == "3":
        delete_movie()
    elif choice == "4":
        add_halls()
    elif choice == "5":
        show_halls()
    elif choice == "6":
        break
    else:
        print("Invalid choice. Please try again.")
