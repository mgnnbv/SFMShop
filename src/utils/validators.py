def age_validate(age):
    if age < 18:
        return False
    return True

def email_validate(email):
    if "@" not in email:
        return False
    return True