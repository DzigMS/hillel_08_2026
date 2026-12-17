import json
import logging

import requests

from constants import (
    BOOK_STORE_API,
    BOOKS_ENDPOINT,
    USER_ENDPOINT,
    GENERATE_TOKEN_ENDPOINT, ACCOUNT_API, AUTH_ENDPOINT
)


def json_to_book(books):
    return [
        Book(book['title'], book['author'], book['isbn'])
        for book in books
    ]


def user_to_json(user):
    return json.dumps(user_to_data(user))


def user_to_data(user):
    return {
        'userName': user.username,
        'password': user.password,
    }


def json_to_user(user_json):
    # data = json.loads(user_json)
    books = json_to_book(user_json['books'])
    user_id = user_json['userID'] if 'userID' in user_json else None
    return User(username=user_json['username'], user_id=user_id, books=books)


def json_to_error(error_json):
    return ResponseError(error_json['code'], error_json['message'])


class ResponseError:
    def __init__(self, code, message):
        self.code = code
        self.message = message

    def __str__(self):
        return self.message


class User:
    def __init__(self, username=None, password=None, user_id=None, books=None):
        if books is None:
            books = []
        self.username = username
        self.password = password
        self.id = user_id
        self.token = None
        self.books = books


class Book:
    def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.isbn = isbn


class DemoQaClient:
    def __init__(self, url=BOOK_STORE_API):
        self.url = url
        self.response_status = None
        self.response_body = None
        self.error = None

    def register_user(self, user):
        resp = requests.post(ACCOUNT_API + USER_ENDPOINT, json=user_to_data(user))
        self.response_status = resp.status_code
        logging.info(f'registration {user.username} with data {user_to_data(user)} and resp {resp.text}')
        if resp.status_code != 201:
            self.response_body = None
            self.error = resp.text
        else:
            self.response_body = json_to_user(resp.json())
        return self.response_body

    def generate_token(self, user: User):
        resp = requests.post(ACCOUNT_API + GENERATE_TOKEN_ENDPOINT, json=user_to_data(user))
        if resp.status_code != 200:
            user.token = None
            self.response_body = user
            self.error = resp.text
        else:
            user.token = resp.json()['token']
            self.response_body = user
        return user.token

    def is_authorized(self, user):
        resp = requests.post(ACCOUNT_API + AUTH_ENDPOINT, json=user_to_data(user))
        logging.info(
            f'Authorized user {user.username} with token {user.token} response={resp.status_code} {resp.text}'
        )
        logging.info(f'Authorized user {user_to_json(user)} response={resp.status_code} {resp.text}')
        if resp.status_code != 200:
            user.token = None
            self.response_body = False
            self.error = json_to_error(resp.json())
        else:
            self.response_body = True
        return self.response_body

    def get_user_info(self, user):
        endpoint = f'{ACCOUNT_API}{USER_ENDPOINT}/{user.id}'
        response = requests.get(
            url=endpoint,
            headers={
                'authorization': f'Bearer {user.token}',
                'accept': 'application/json',
                'content-type': 'application/json; charset=utf-8'
            }
        )
        self.response_status = response.status_code
        logging.info(f'response = {response.text} type={response.headers}')
        self.response_body = response.json()
        return json_to_user(self.response_body)

    def get_all_books(self):
        response = requests.get(BOOK_STORE_API + BOOKS_ENDPOINT)
        self.response_status = response.status_code
        data = response.json()
        # for book in data['books']:
        self.response_body = json_to_book(data['books'])

    def delete_user(self, user: User):
        endpoint = f'{ACCOUNT_API}{USER_ENDPOINT}/{user.id}'
        response = requests.delete(
            url=endpoint,
            headers={
                'authorization': f'Bearer {user.token}',
                'accept': 'application/json',
                'content-type': 'application/json; charset=utf-8'
            }
        )
        self.response_status = response.status_code
        logging.info(f'status = {self.response_status} response = {response.text} type={response.headers}')
        # self.response_body = response.json()
        # return self.response_body
