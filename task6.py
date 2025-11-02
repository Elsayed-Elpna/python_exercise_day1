def add_contact():
    name = input("name ")
    phone = input("phone ")
    email = input("email ")

    with open("cont.txt", "a") as file:
        file.write(f"{name}|{phone}|{email}\n")


def view_contacts():
    try:
        with open("cont.txt", "r") as file:
            lines = file.readlines()
            if not lines:
                print("not found")
                return

            for i, line in enumerate(lines, 1):
                name, phone, email = line.strip().split("|")
                print(f"{i}. {name} | {phone} | {email}")

    except FileNotFoundError:
        print("no found")


def search_contact():
    search_name = input("name to search ").lower()
    found = False

    try:
        with open("cont.txt", "r") as file:
            for line in file:
                name, phone, email = line.strip().split("|")
                if search_name in name.lower():
                    print(f"Found: {name} | {phone} | {email}")
                    found = True
                    break
        if not found:
            print("no found")

    except FileNotFoundError:
        print("file not found")


def delete_contact():
    delete_name = input("name to delete ").lower()
    found = False
    new_lines = []

    try:
        with open("cont.txt", "r") as file:
            for line in file:
                name, phone, email = line.strip().split("|")
                if delete_name != name.lower():
                    new_lines.append(line)
                else:
                    found = True

        if found:
            with open("cont.txt", "w") as file:
                file.writelines(new_lines)

        else:
            print("no found")

    except FileNotFoundError:
        print("file not found")


def update_contact():
    update_name = input("Enter name to update ").lower()
    found = False
    new_lines = []

    try:
        with open("cont.txt", "r") as file:
            for line in file:
                name, phone, email = line.strip().split("|")
                if update_name == name.lower():
                    print("Enter new details:")
                    new_name = input("new name ")
                    new_phone = input("new phone")
                    new_email = input("Nnew email")
                    new_lines.append(f"{new_name}|{new_phone}|{new_email}\n")
                    found = True
                else:
                    new_lines.append(line)

        if found:
            with open("cont.txt", "w") as file:
                file.writelines(new_lines)
        else:
            print("not found.")

    except FileNotFoundError:
        print(" file not  found ")


while True:
    print("add contact")
    print("view all contacts")
    print("search contact")
    print("delete contact")
    print("update contact")
    print("exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_contact()
    elif choice == "2":
        view_contacts()
    elif choice == "3":
        search_contact()
    elif choice == "4":
        delete_contact()
    elif choice == "5":
        update_contact()
    elif choice == "6":
        print("bye")
        break
    else:
        print("put right choice pls")
