import auth
import file_handler
import os

STORAGE_FOLDER = "storage"


def show_menu():
    print("\n==============================")
    print(" FILE SERVER MENU")
    print("==============================")
    print("1. Upload a file (write)")
    print("2. Read a file")
    print("3. List all files")
    print("4. Delete a file")
    print("5. Logout")
    print("==============================")


def main():

    file_handler.create_folder(STORAGE_FOLDER)

    print("==============================")
    print(" Welcome to Khushi's File Server!")
    print("==============================")


    while True:
        print("\n1. Register")
        print("2. Login")
        choice = input("Choose: ")

        if choice == "1":
            username = input("Enter username: ")
            password = input("Enter password: ")
            print(auth.register_user(username, password))

        elif choice == "2":
            username = input("Enter username: ")
            password = input("Enter password: ")
            token, message = auth.login_user(username, password)
            print(message)

            if token:

                while True:
                    show_menu()
                    operation = input("Choose operation: ")


                    valid, user = auth.validate_token(token)
                    if not valid:
                        print("Session expired. Please login again.")
                        break

                    if operation == "1":
                        filename = input("Enter filename to create: ")
                        content = input("Enter content: ")
                        path = os.path.join(STORAGE_FOLDER, filename)
                        print(file_handler.write_file(path, content))

                    elif operation == "2":
                        filename = input("Enter filename to read: ")
                        path = os.path.join(STORAGE_FOLDER, filename)
                        print(file_handler.read_file(path))

                    elif operation == "3":
                        files = file_handler.list_files(STORAGE_FOLDER)
                        print("Files in storage:", files)

                    elif operation == "4":
                        filename = input("Enter filename to delete: ")
                        path = os.path.join(STORAGE_FOLDER, filename)
                        print(file_handler.delete_file(path))

                    elif operation == "5":
                        print(auth.logout_user(token))
                        break

                    else:
                        print("Invalid option, try again.")
        else:
            print("Invalid choice.")


main()
