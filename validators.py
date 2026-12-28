from datetime import datetime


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