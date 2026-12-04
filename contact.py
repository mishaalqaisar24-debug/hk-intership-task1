import json
import os

FILENAME = "contacts.json"


def load_contacts():
  if os.path.exists(FILENAME):
    try:
      with open(FILENAME, "r") as file:
        return json.load(file)
    except json.JSONDecodeError:
      return []
  return []


def save_contacts(contacts):
  with open(FILENAME, "w") as file:
    json.dump(contacts, file, indent=4)


def add_contact(contacts):
  print("\n--- Add New Contact ---")
  name = input("Enter Full Name: ").strip()
  if not name:
    print("Error: Name cannot be empty.")
    return

  phone = input("Enter Phone Number: ").strip()
  if not phone:
    print("Error: Phone number cannot be empty.")
    return

  email = input("Enter Email Address: ").strip()
  city = input("Enter City: ").strip()
  company = input("Enter Company: ").strip()

  # Generate unique ID based on existing contacts
  new_id = str(max([int(c.get("id", 0)) for c in contacts], default=0) + 1)

  contact = {
      "id": new_id,
      "name": name,
      "phone": phone,
      "email": email,
      "city": city,
      "company": company,
  }

  contacts.append(contact)
  save_contacts(contacts)
  print(f"Success: Contact '{name}' added successfully with ID {new_id}!")


def view_contacts(contacts):
  if not contacts:
    print("\nNo contacts found.")
    return

  print(
      "\n"
      + "=" * 85
      + f"\n{'ID':<5} {'Name':<20} {'Phone':<15} {'Email':<20} {'City':<12}"
      f" {'Company':<12}\n"
      + "=" * 85
  )
  for c in contacts:
    print(
        f"{c.get('id'):<5} {c.get('name'):<20} {c.get('phone'):<15}"
        f" {c.get('email'):<20} {c.get('city'):<12} {c.get('company'):<12}"
    )
  print("=" * 85)


def search_contacts(contacts):
  if not contacts:
    print("\nNo contacts to search.")
    return

  print("\n--- Search Contacts ---")
  print("1. By Name")
  print("2. By Phone")
  print("3. By Email")
  choice = input("Choose search option (1-3): ").strip()

  results = []
  if choice == "1":
    query = input("Enter name to search: ").strip().lower()
    results = [c for c in contacts if query in c["name"].lower()]
  elif choice == "2":
    query = input("Enter phone number to search: ").strip()
    results = [c for c in contacts if query in c["phone"]]
  elif choice == "3":
    query = input("Enter email to search: ").strip().lower()
    results = [c for c in contacts if query in c["email"].lower()]
  else:
    print("Invalid choice.")
    return

  if results:
    print(f"\nFound {len(results)} matching contact(s):")
    view_contacts(results)
  else:
    print("\nNo matching contacts found.")


def filter_contacts(contacts):
  if not contacts:
    print("\nNo contacts to filter.")
    return

  print("\n--- Filter Contacts ---")
  print("1. By City")
  print("2. By Company")
  choice = input("Choose filter option (1-2): ").strip()

  results = []
  if choice == "1":
    query = input("Enter city name: ").strip().lower()
    results = [c for c in contacts if query == c["city"].lower()]
  elif choice == "2":
    query = input("Enter company name: ").strip().lower()
    results = [c for c in contacts if query == c["company"].lower()]
  else:
    print("Invalid choice.")
    return

  if results:
    print(f"\nFound {len(results)} matching contact(s):")
    view_contacts(results)
  else:
    print("\nNo matching contacts found.")


def update_contact(contacts):
  if not contacts:
    print("\nNo contacts to update.")
    return

  view_contacts(contacts)
  contact_id = input(
      "\nEnter the ID of the contact you want to update: "
  ).strip()

  target = None
  for c in contacts:
    if c["id"] == contact_id:
      target = c
      break

  if not target:
    print("Error: Contact ID not found.")
    return

  print(
      f"\nUpdating contact: {target['name']}. Leave blank to keep existing"
      " value."
  )

  new_name = input(f"New Name [{target['name']}]: ").strip()
  new_phone = input(f"New Phone [{target['phone']}]: ").strip()
  new_email = input(f"New Email [{target['email']}]: ").strip()
  new_city = input(f"New City [{target['city']}]: ").strip()
  new_company = input(f"New Company [{target['company']}]: ").strip()

  if new_name:
    target["name"] = new_name
  if new_phone:
    target["phone"] = new_phone
  if new_email:
    target["email"] = new_email
  if new_city:
    target["city"] = new_city
  if new_company:
    target["company"] = new_company

  save_contacts(contacts)
  print("Success: Contact updated successfully!")


def delete_contact(contacts):
  if not contacts:
    print("\nNo contacts to delete.")
    return

  view_contacts(contacts)
  contact_id = input(
      "\nEnter the ID of the contact you want to delete: "
  ).strip()

  initial_len = len(contacts)
  contacts[:] = [c for c in contacts if c["id"] != contact_id]

  if len(contacts) < initial_len:
    save_contacts(contacts)
    print("Success: Contact deleted successfully!")
  else:
    print("Error: Contact ID not found.")


def main():
  contacts_list = load_contacts()

  while True:
    print("\n===============================")
    print("   CLI CONTACT MANAGEMENT SYSTEM")
    print("===============================")
    print("1. View All Contacts")
    print("2. Add New Contact")
    print("3. Search Contacts")
    print("4. Filter Contacts")
    print("5. Update Contact")
    print("6. Delete Contact")
    print("7. Exit")

    choice = input("\nSelect an option (1-7): ").strip()

    if choice == "1":
      view_contacts(contacts_list)
    elif choice == "2":
      add_contact(contacts_list)
    elif choice == "3":
      search_contacts(contacts_list)
    elif choice == "4":
      filter_contacts(contacts_list)
    elif choice == "5":
      update_contact(contacts_list)
    elif choice == "6":
      delete_contact(contacts_list)
    elif choice == "7":
      print("\nExiting program. Goodbye!")
      break
    else:
      print("\nInvalid choice! Please enter a number between 1 and 7.")


if __name__ == "__main__":
  main()