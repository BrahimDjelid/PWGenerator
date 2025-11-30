import random
import string

def get_password():
    characters = list(string.ascii_letters + string.digits + "!@#$%^&*()")
    random.shuffle(characters)
    password =[random.choice(characters) for i in range (10)]
    random.shuffle(password)
    return "".join(password)

get_password()