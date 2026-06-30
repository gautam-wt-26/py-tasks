import re

def validate_emails(emails):
    pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    return [email for email in emails if re.match(pattern, email)]

# Example
emails = ["test@gmail.com", "invalid@com", "hello@domain.org"]
print(validate_emails(emails))