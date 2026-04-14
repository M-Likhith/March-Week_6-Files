class Contact:
    def __init__(self, name, mobile, email):
        self.name = name
        self.mobile = mobile
        self.email = email

class Contactsystem:
    def __init__(self):
        self.contacts = []  

    def add_contact(self):
        name = input("Enter Name: ")
        mobile = int(input("Enter Mobile No: "))
        email = input("Enter Email ID: ")
        self.contacts[name] = Contact(name, mobile, email)
        print(f"Contact for {name} added successfully!")

    def update_contact(self):
        name = input("Enter the name of the contact to update: ")
        if name in self.contacts:
            new_mobile = input(f"Enter new mobile no for {name}: ")
            old_mobile = self.contacts[name].mobile
            self.contacts[name].mobile = new_mobile
            print(f"\nUpdate Successful!")
            print(f"Old Mobile No: {old_mobile}")
            print(f"New Mobile No: {new_mobile}")
        else:
            print("Contact not found.")

    def list_contacts(self):
        if not self.contacts:
            print("No contacts found.")
            return
        print("\n--- Contact List ---")
        for contact in self.contacts.values():
            print(f"Name: {contact.name} | Mobile: {contact.mobile} | Email: {contact.email}")

    def delete_contact(self):
        name = input("Enter the name of the contact to delete: ")
        if name in self.contacts:
            del self.contacts[name]
            print(f"Contact {name} deleted.")
        else:
            print("Contact not found.")


def main():
    system = Contactsystem()
    
    while True:
        print("\n--- Contact Management System ---")
        print("1) Add Contact")
        print("2) Update Contact")
        print("3) List of Contacts")
        print("4) Delete Contact")
        print("5) Exit")
        
        option = input("\nChoose an option (1-5): ")

        if option == '1':
            system.add_contact()
        elif option == '2':
            system.update_contact()
        elif option == '3':
            system.list_contacts()
        elif option == '4':
            system.delete_contact()
        elif option == '5':
            print("Stop")
            break
        else:
            print("Invalid choice, please try again.")

if __name__ == "__main__":
    main()
