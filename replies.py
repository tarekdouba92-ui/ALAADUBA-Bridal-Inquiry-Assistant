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