#how to use: in terminal, type python contactbook/main.py (name) -n (number) -e (email)
#both perimeters do not have to be filled.



import argparse
import sys
import os
import json

CONTACTS_FILE = "contacts.json"

def load_contacts():
    if not os.path.exists(CONTACTS_FILE):
        return []
    with open(CONTACTS_FILE, "r") as file:
        return json.load(file)

def save_contacts(contacts):
    with open(CONTACTS_FILE, "w") as file:
        json.dump(contacts, file, indent=2)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("-v", "--version", action = "version", version = "Version: 0.0.1", help = "Shows the version of the code.")
    parser.add_argument("contact", type=str, nargs="?", help="Contacts to add")
    parser.add_argument("-n", "--number", type = int, help = "Set contact number. To be added after python main.py (contact name).")
    parser.add_argument("-l", "--list", help="List all contacts", action="store_true")
    parser.add_argument("-e", "--email", type=str, help="Add an email by ID")
    parser.add_argument("-d", "--delete", type=int, help="Delete a contact by ID")
    args = parser.parse_args()

    if len(sys.argv) == 1:
        parser.print_help(sys.stderr)
        sys.exit(1)
        
    # if args.contact:
        
    #     contacts = load_contacts()

    #     if len(contacts) == 0:
    #         new_id = 1
    #     else:
    #         new_id = contacts[-1]["id"] + 1

    #     contacts.append({"id": new_id, "contacts": args.contact, "done": False})
    #     save_contacts(contacts)

    #     print(f"contact {args.contact} added with ID of {new_id}")


    if args.list:
        contacts = load_contacts()
        if len(contacts) == 0:
            print("No contacts yet!")
            sys.exit(0)
        for contact in contacts:
            status = "x" if contact["done"] else " "
            print(f"[{status}] {contact['id']}: {contact['contact']}, Prioriry: {contact['number']}")
        sys.exit(0)

    # elif args.complete:
    #     contacts = load_contacts()
    #     if len(contacts) == 0:
    #         new_id = 1
    #     else:
    #         new_id = contacts[-1]["id"] + 1
    #     contacts.append({"id": new_id, "contact": args.contact, "done": False, "number": args.number})
    #     save_contacts(contacts)

    #     print(f"contact {args.contact} added with ID of {new_id} and number of {args.number}")

    elif args.delete:
        contacts = load_contacts()
        new_contacts = []
        for contact in contacts:
            if contact["id"] != args.delete:
                new_contacts.append(contact)
        save_contacts(new_contacts)
        print(f"contact with ID of {args.delete} deleted")

    elif args.contact:
        contacts = load_contacts()
        if len(contacts) == 0:
            new_id = 1
        else:
            new_id = contacts[-1]["id"] + 1
        contacts.append({"id": new_id, "contact": args.contact, "done": False, "number": args.number, "email": args.email})
        save_contacts(contacts)

        print(f"contact {args.contact} added with ID of {new_id}, number of {args.number} and email of {args.email}")



if __name__ == "__main__":
    main()