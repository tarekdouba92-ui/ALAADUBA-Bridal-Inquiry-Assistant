import csv
import os
from datetime import datetime
from config import CLIENTS_FILE, REPLY_FILE, EXPORT_FOLDER

def get_required_input(prompt):
    while True:
        value = input(prompt).strip()

        if value:
            return value

        print("This field cannot be empty. Please enter a value.")

def get_menu_choice(prompt, valid_choices):
    while True:
        choice = input(prompt).strip()

        if choice in valid_choices:
            return choice

        print(f"Invalid choice. Please choose: {', '.join(valid_choices)}")

def get_phone_input(prompt):
    while True:
        phone = input(prompt).strip()

        cleaned_phone = phone.replace(" ", "").replace("-", "")

        if cleaned_phone.startswith("+"):
            number_part = cleaned_phone[1:]
        else:
            number_part = cleaned_phone

        if number_part.isdigit() and 7 <= len(number_part) <= 15:
            return phone

        print("Invalid phone number. Please enter 7-15 digits. You can use +, spaces, or hyphens.")

def get_language_input(prompt):
    while True:
        language = input(prompt).strip().lower()

        if language in ["english", "arabic"]:
            return language

        print("Invalid language. Please enter English or Arabic.")

def get_wedding_date_input(prompt):
    while True:
        wedding_date = input(prompt).strip()

        if wedding_date.lower() in ["tbd", "unknown", "not sure"]:
            return wedding_date

        date_formats = ["%Y-%m-%d", "%d/%m/%Y", "%d.%m.%Y", "%d-%m-%Y"]

        for date_format in date_formats:
            try:
                parsed_date = datetime.strptime(wedding_date, date_format)
                return parsed_date.strftime("%Y-%m-%d")
            except ValueError:
                pass

        print("Invalid date. Please use YYYY-MM-DD, DD/MM/YYYY, DD.MM.YYYY, or type TBD.")
def get_country_input(prompt):
    countries = {
        "israel": "Israel",
        "il": "Israel",
        "ישראל": "Israel",
        "uae": "United Arab Emirates",
        "united arab emirates": "United Arab Emirates",
        "الإمارات": "United Arab Emirates",
        "ksa": "Saudi Arabia",
        "saudi arabia": "Saudi Arabia",
        "السعودية": "Saudi Arabia",
        "iraq": "Iraq",
        "العراق": "Iraq",
        "qatar": "Qatar",
        "kuwait": "Kuwait",
        "bahrain": "Bahrain",
        "oman": "Oman",
        "jordan": "Jordan",
        "uk": "United Kingdom",
        "united kingdom": "United Kingdom",
        "usa": "United States",
        "united states": "United States"
    }

    while True:
        country = input(prompt).strip()
        normalized = country.lower()

        if normalized in countries:
            return countries[normalized]

        if country:
            confirm = input("Country not recognized. Keep it anyway? (yes/no): ").strip().lower()

            if confirm == "yes":
                return country

        print("Please enter a valid country name.")

def generate_reply(client_name, country, dress_type, inquiry_type):
    if inquiry_type == "1":
        reply = f"""
Dear {client_name},

Thank you for reaching out to ALAADUBA.

We would be honored to assist you with your {dress_type} inquiry.
Since you are contacting us from {country}, we can guide you through the process clearly and professionally.

To begin, we would love to understand your wedding date, preferred style, and whether you are looking for a custom-made or ready-to-wear piece.

Warm regards,
ALAADUBA Team
"""

    elif inquiry_type == "2":
        reply = f"""
Dear {client_name},

Thank you for your interest in ALAADUBA.

Regarding pricing, each {dress_type} is priced according to the design, materials, handwork, and level of customization required.

Once we understand your preferred direction, timeline, and details, we can guide you with a more accurate quotation.

Warm regards,
ALAADUBA Team
"""

    elif inquiry_type == "3":
        reply = f"""
Dear {client_name},

Thank you for contacting ALAADUBA.

We would be happy to assist you with arranging an appointment.
Please share your preferred date, available time, and whether your visit is for bridal, evening wear, or a custom-made consultation.

Warm regards,
ALAADUBA Team
"""

    else:
        reply = f"""
Dear {client_name},

Thank you for reaching out to ALAADUBA.

We would be happy to assist you. Please share more details about your inquiry so our team can guide you properly.

Warm regards,
ALAADUBA Team
"""

    return reply

def save_client(client_name, phone, country, dress_type, wedding_date, language, inquiry_type, status, reply):
    file_name = CLIENTS_FILE
    file_exists = os.path.exists(file_name)

    clean_reply = " ".join(reply.split())

    with open(file_name, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        if not file_exists:
            writer.writerow([
                "Date",
                "Client Name",
                "Phone",
                "Country",
                "Dress Type",
                "Wedding Date",
                "Language",
                "Inquiry Type",
                "Status",
                "Reply"
            ])

        writer.writerow([
            datetime.now().strftime("%Y-%m-%d %H:%M"),
            client_name,
            phone,
            country,
            dress_type,
            wedding_date,
            language,
            inquiry_type,
            status,
            clean_reply
        ])

def create_new_inquiry():
    client_name = get_required_input("Client name: ")
    phone = get_phone_input("Client phone: ")
    country = get_country_input("Client country: ")
    dress_type = get_required_input("Dress type: ")
    wedding_date = get_wedding_date_input("Wedding date: ")
    language = get_language_input("Language English/Arabic: ")
    print("\nChoose inquiry type:")
    print("1 - New bridal inquiry")
    print("2 - Price request")
    print("3 - Appointment request")

    inquiry_type = get_menu_choice("Enter number: ", ["1", "2", "3"])

    inquiry_labels = {
    "1": "New bridal inquiry",
    "2": "Price request",
    "3": "Appointment request"
    }

    inquiry_label = inquiry_labels.get(inquiry_type, "General inquiry")

    status_labels = {
        "1": "Waiting for details",
        "2": "Price requested",
        "3": "Appointment requested"
    }

    status = status_labels.get(inquiry_type, "New inquiry")


    reply = generate_reply(client_name, country, dress_type, inquiry_type)

    print(reply)

    with open(REPLY_FILE, "w", encoding="utf-8") as file:
        file.write(reply)

    save_client(client_name, phone, country, dress_type, wedding_date, language, inquiry_label, status, reply)

    print("Client saved successfully.")

def view_saved_clients():
    file_name = CLIENTS_FILE

    if not os.path.exists(file_name):
        print("No clients saved yet.")
        return

    with open(file_name, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        print("\nSaved Clients:")

        for index, row in enumerate(reader, start=1):
            print(f"""
Client #{index}
Name: {row["Client Name"]}
Phone: {row["Phone"]}
Country: {row["Country"]}
Dress Type: {row["Dress Type"]}
Wedding Date: {row["Wedding Date"]}
Inquiry Type: {row["Inquiry Type"]}
Status: {row["Status"]}
""")
            
def search_client():
    file_name = CLIENTS_FILE

    if not os.path.exists(file_name):
        print("No clients saved yet.")
        return

    search_term = input("Enter client name or phone: ").lower().strip()
    found = False

    with open(file_name, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for index, row in enumerate(reader, start=1):
            client_name = row["Client Name"].lower()
            phone = row["Phone"].lower()

            if search_term in client_name or search_term in phone:
                found = True
                print(f"""
Client #{index}
Name: {row["Client Name"]}
Phone: {row["Phone"]}
Country: {row["Country"]}
Dress Type: {row["Dress Type"]}
Wedding Date: {row["Wedding Date"]}
Inquiry Type: {row["Inquiry Type"]}
Status: {row["Status"]}
""")

    if not found:
        print("No matching client found.")
def update_client_status():
    file_name = CLIENTS_FILE

    if not os.path.exists(file_name):
        print("No clients saved yet.")
        return

    search_term = input("Enter client name or phone to update: ").lower().strip()
    clients = []
    found = False

    with open(file_name, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            clients.append(row)

    for index, row in enumerate(clients, start=1):
        client_name = row["Client Name"].lower()
        phone = row["Phone"].lower()

        if search_term in client_name or search_term in phone:
            found = True

            print(f"""
Client found:
Name: {row["Client Name"]}
Phone: {row["Phone"]}
Current Status: {row["Status"]}
""")

            print("Choose new status:")
            print("1 - Waiting for details")
            print("2 - Price requested")
            print("3 - Appointment requested")
            print("4 - Follow-up needed")
            print("5 - Closed")

            status_choice = input("Enter number: ")

            status_options = {
                "1": "Waiting for details",
                "2": "Price requested",
                "3": "Appointment requested",
                "4": "Follow-up needed",
                "5": "Closed"
            }

            new_status = status_options.get(status_choice)

            if new_status:
                row["Status"] = new_status
                print("Status updated successfully.")
            else:
                print("Invalid status choice.")

    if not found:
        print("No matching client found.")
        return

    with open(file_name, "w", newline="", encoding="utf-8") as file:
        fieldnames = [
            "Date",
            "Client Name",
            "Phone",
            "Country",
            "Dress Type",
            "Wedding Date",
            "Language",
            "Inquiry Type",
            "Status",
            "Reply"
        ]

        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(clients)
def add_client_note():
    file_name = CLIENTS_FILE

    if not os.path.exists(file_name):
        print("No clients saved yet.")
        return

    search_term = input("Enter client name or phone to add note: ").lower().strip()

    clients = []
    found = False

    with open(file_name, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            clients.append(row)

    for row in clients:
        client_name = row.get("Client Name", "").lower()
        phone = row.get("Phone", "").lower()

        if search_term in client_name or search_term in phone:
            found = True

            print(f"""
Client found:
Name: {row.get("Client Name", "")}
Phone: {row.get("Phone", "")}
Current Status: {row.get("Status", "")}
Current Notes: {row.get("Notes", "No notes yet")}
""")

            new_note = input("Enter new note: ").strip()

            if new_note:
                current_notes = row.get("Notes", "").strip()
                note_time = datetime.now().strftime("%Y-%m-%d %H:%M")
                full_note = note_time + " - " + new_note

                if current_notes:
                    row["Notes"] = current_notes + " | " + full_note
                else:
                    row["Notes"] = full_note

                print("Note added successfully.")
            else:
                print("No note entered.")

    if not found:
        print("No matching client found.")
        return

    with open(file_name, "w", newline="", encoding="utf-8") as file:
        fieldnames = [
            "Date",
            "Client Name",
            "Phone",
            "Country",
            "Dress Type",
            "Wedding Date",
            "Language",
            "Inquiry Type",
            "Status",
            "Reply",
            "Notes"
        ]

        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(clients)

def view_client_profile():
    file_name = CLIENTS_FILE

    if not os.path.exists(file_name):
        print("No clients saved yet.")
        return

    search_term = input("Enter client name or phone to view profile: ").lower().strip()

    found = False

    with open(file_name, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for index, row in enumerate(reader, start=1):
            client_name = row.get("Client Name", "").lower()
            phone = row.get("Phone", "").lower()

            if search_term in client_name or search_term in phone:
                found = True

                print(f"""
================================
Full Client Profile #{index}
================================
Date: {row.get("Date", "")}
Name: {row.get("Client Name", "")}
Phone: {row.get("Phone", "")}
Country: {row.get("Country", "")}
Dress Type: {row.get("Dress Type", "")}
Wedding Date: {row.get("Wedding Date", "")}
Language: {row.get("Language", "")}
Inquiry Type: {row.get("Inquiry Type", "")}
Status: {row.get("Status", "")}
Reply: {row.get("Reply", "")}
Notes: {row.get("Notes", "No notes yet")}
================================
""")

    if not found:
        print("No matching client found.")

def export_client_profile():
    file_name = CLIENTS_FILE

    if not os.path.exists(file_name):
        print("No clients saved yet.")
        return

    search_term = input("Enter client name or phone to export profile: ").lower().strip()

    if not search_term:
        print("Search term cannot be empty.")
        return

    found = False

    with open(file_name, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for index, row in enumerate(reader, start=1):
            client_name = row.get("Client Name", "").lower()
            phone = row.get("Phone", "").lower()

            if search_term in client_name or search_term in phone:
                found = True

                display_name = row.get("Client Name", "client").strip()

                if not display_name:
                    display_name = "client"

                safe_name = display_name.lower().replace(" ", "_")

                for char in ['\\', '/', ':', '*', '?', '"', '<', '>', '|']:
                    safe_name = safe_name.replace(char, "")

                os.makedirs(EXPORT_FOLDER, exist_ok=True)

                export_time = datetime.now().strftime("%Y-%m-%d_%H-%M")
                export_file = os.path.join(EXPORT_FOLDER, f"{safe_name}_profile_{export_time}.txt")

                profile_text = f"""
================================
ALAADUBA Client Profile #{index}
================================

Date: {row.get("Date", "")}
Name: {row.get("Client Name", "")}
Phone: {row.get("Phone", "")}
Country: {row.get("Country", "")}
Dress Type: {row.get("Dress Type", "")}
Wedding Date: {row.get("Wedding Date", "")}
Language: {row.get("Language", "")}
Inquiry Type: {row.get("Inquiry Type", "")}
Status: {row.get("Status", "")}

Reply:
{row.get("Reply", "")}

Notes:
{row.get("Notes", "No notes yet")}

================================
Exported: {datetime.now().strftime("%Y-%m-%d %H:%M")}
================================
"""

                with open(export_file, "w", encoding="utf-8") as output_file:
                    output_file.write(profile_text)

                print(f"Client profile exported successfully: {export_file}")

def edit_client_details():
    file_name = CLIENTS_FILE

    if not os.path.exists(file_name):
        print("No clients saved yet.")
        return

    search_term = input("Enter client name or phone to edit: ").lower().strip()

    clients = []
    found = False

    with open(file_name, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            clients.append(row)

    for row in clients:
        client_name = row.get("Client Name", "").lower()
        phone = row.get("Phone", "").lower()

        if search_term in client_name or search_term in phone:
            found = True

            print(f"""
Client found:
Name: {row.get("Client Name", "")}
Phone: {row.get("Phone", "")}
Country: {row.get("Country", "")}
Dress Type: {row.get("Dress Type", "")}
Wedding Date: {row.get("Wedding Date", "")}
Language: {row.get("Language", "")}
Inquiry Type: {row.get("Inquiry Type", "")}
Status: {row.get("Status", "")}
""")

            print("What do you want to edit?")
            print("1 - Client Name")
            print("2 - Phone")
            print("3 - Country")
            print("4 - Dress Type")
            print("5 - Wedding Date")
            print("6 - Language")
            print("7 - Inquiry Type")
            print("8 - Status")
            print("9 - Cancel")

            edit_choice = input("Choose an option: ").strip()

            if edit_choice == "1":
                row["Client Name"] = input("Enter new client name: ").strip()
            elif edit_choice == "2":
                row["Phone"] = input("Enter new phone: ").strip()
            elif edit_choice == "3":
                row["Country"] = input("Enter new country: ").strip()
            elif edit_choice == "4":
                row["Dress Type"] = input("Enter new dress type: ").strip()
            elif edit_choice == "5":
                row["Wedding Date"] = input("Enter new wedding date: ").strip()
            elif edit_choice == "6":
                row["Language"] = input("Enter new language: ").strip()
            elif edit_choice == "7":
                row["Inquiry Type"] = input("Enter new inquiry type: ").strip()
            elif edit_choice == "8":
                print("Choose new status:")
                print("1 - New bridal inquiry")
                print("2 - Waiting for details")
                print("3 - Appointment requested")
                print("4 - Follow-up needed")
                print("5 - Closed")

                status_choice = input("Enter number: ").strip()

                if status_choice == "1":
                    row["Status"] = "New bridal inquiry"
                elif status_choice == "2":
                    row["Status"] = "Waiting for details"
                elif status_choice == "3":
                    row["Status"] = "Appointment requested"
                elif status_choice == "4":
                    row["Status"] = "Follow-up needed"
                elif status_choice == "5":
                    row["Status"] = "Closed"
                else:
                    print("Invalid status choice.")
                    return
            elif edit_choice == "9":
                print("Edit cancelled.")
                return
            else:
                print("Invalid choice.")
                return

            print("Client details updated successfully.")
            break

    if not found:
        print("No matching client found.")
        return

    with open(file_name, "w", newline="", encoding="utf-8") as file:
        fieldnames = [
            "Date",
            "Client Name",
            "Phone",
            "Country",
            "Dress Type",
            "Wedding Date",
            "Language",
            "Inquiry Type",
            "Status",
            "Reply",
            "Notes"
        ]

        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(clients)

    if not found:
        print("No matching client found.")

while True:
 print("\nWelcome to ALAADUBA Bridal Assistant")
 print("1 - Create new inquiry")
 print("2 - View saved clients")
 print("3 - Search client")
 print("4 - Update client status")
 print("5 - Add client note")
 print("6 - View full client profile")
 print("7 - Export client profile")
 print("8 - Edit client details")
 print("9 - Exit") 
 choice = get_menu_choice("Choose an option: ", ["1", "2", "3", "4", "5", "6", "7", "8", "9"])

 if choice == "1":
        create_new_inquiry()

 elif choice == "2":
        view_saved_clients()

 elif choice == "3":
        search_client()

 elif choice == "4":
     update_client_status()

 elif choice == "5":
    add_client_note()

 elif choice == "6":
    view_client_profile()

 elif choice == "7":
    export_client_profile()

 elif choice == "8":
    edit_client_details()

 elif choice == "9":
    print("Goodbye.")
    break
 
else:
    print("Invalid choice. Please choose 1, 2, 3, 4, 5, 6, 7, 8, or 9.")

    