import random
import string


def email_password_generate():
    email_length = random.randint(5, 13)
    email = ''.join(random.choices(string.ascii_lowercase + string.digits, k=email_length)) + '@mail.ru'
    password_length = random.randint(6, 14)
    password = ''.join(random.choices(string.ascii_letters + string.digits, k=password_length))
    return email, password
