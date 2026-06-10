
import random
import string

class Help:
    def generate_random_email():
        random_text = ''.join(random.choices(string.ascii_lowercase + string.digits, k=8))
        return f"{random_text}@test.ru"