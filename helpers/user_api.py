import random

import requests

from data.urls import LOGIN_URL, REGISTER_URL, USER_URL


def generate_random_user_data():
    suffix = random.randint(100000, 999999)
    return {
        'email': f'ui_test_{suffix}@yandex.ru',
        'password': 'password',
        'name': 'UITest'
    }


def create_user():
    payload = generate_random_user_data()
    response = requests.post(REGISTER_URL, json=payload)
    return payload, response


def login_user(email, password):
    payload = {
        'email': email,
        'password': password
    }
    return requests.post(LOGIN_URL, json=payload)


def delete_user(access_token):
    headers = {'Authorization': access_token}
    return requests.delete(USER_URL, headers=headers)