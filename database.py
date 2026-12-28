import csv
import os
from datetime import datetime

from config import CLIENTS_FILE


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


def read_clients():
    if not os.path.exists(CLIENTS_FILE):
        return None

    with open(CLIENTS_FILE, "r", encoding="utf-8") as file:
        return list(csv.DictReader(file))