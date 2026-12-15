def organize_contacts(contact_list):
    # Your solution here
    def is_valid_email(email):
        if "@" in email and "." in email and " " not in email:
            return True
        return False
    # 1. Create helper functions for validation
    # - Function to validate email format
    # - Function to clean and validate phone numbers
    def is_valid_phone(phone):
        digits="".join(filter(str.isdigit,phone))
        if len(digits)==10:
            return digits
        else:
            return None
        
    # 2. Process each contact
    # - Clean email (lowercase) and phone (digits only)

    # - Check if email and phone are valid
    # - Check for duplicates
    cleaned_contacts = []
    seen_emails = set()
    seen_phones = set()

    for contact in contact_list:
        # Clean email (lowercase) and phone (digits only)
        cleaned_email = contact['email'].lower()
        cleaned_phone = is_valid_phone(contact['phone'])

        # Check if email and phone are valid
        if not is_valid_email(cleaned_email) or cleaned_phone is None:
            continue

        # Check for duplicates
        if cleaned_email in seen_emails or cleaned_phone in seen_phones:
            continue

        seen_emails.add(cleaned_email)
        seen_phones.add(cleaned_phone)
        cleaned_contacts.append({
            'name': contact['name'],
            'email': cleaned_email,
            'phone': cleaned_phone
        })

    # 3. Return the clean contact list
    return cleaned_contacts
    # 3. Return the clean contact list
    




