import requests
import random
import string
from data.url import url, create_courier_endpoint


TIMEOUT = 10 

def register_new_courier_and_return_login_password():
    def generate_random_string(length):
        letters = string.ascii_lowercase
        random_string = ''.join(random.choice(letters) for i in range(length))
        return random_string

    login_pass = []

    login = generate_random_string(10)
    password = generate_random_string(10)
    first_name = generate_random_string(10)

    payload = {
        "login": login,
        "password": password,
        "firstName": first_name
    }

    response = requests.post(f"{url}{create_courier_endpoint}", data=payload, timeout=TIMEOUT)

    if response.status_code == 201:
        login_pass.append(login)
        login_pass.append(password)
        login_pass.append(first_name)

    return login_pass

def generation_new_data_courier():
    letters = string.ascii_lowercase
    login = ''.join(random.choice(letters) for _ in range(8))
    password = ''.join(random.choice(letters) for _ in range(8))
    first_name = ''.join(random.choice(letters) for _ in range(8))
    return {
        "login": login,
        "password": password,
        "firstName": first_name
    }
