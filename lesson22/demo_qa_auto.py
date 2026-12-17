import logging

import pytest
import requests

from constants import (
    BOOK_STORE_API,
    USER_NAME,
    USER99_ID,
    USER_PASS,
    BOOKS_ENDPOINT, USER99_NAME
)
from models import DemoQaClient, User


def set_up():
    pass


def tear_down():
    pass


@pytest.fixture
def set_up_and_tear_down():
    logging.info(f'running pre-conditions')
    yield DemoQaClient()
    logging.info(f'running post-conditions')


@pytest.fixture
def client():
    return DemoQaClient()


@pytest.fixture
def auth_user(client):
    # test_user = User(USER_NAME, USER_PASS)
    test_user = User(USER99_NAME, USER_PASS)

    if not client.is_authorized(test_user) or not test_user.token:
        client.generate_token(test_user)
    return test_user


def get_all_books_tc():
    logging.info('start test without client')
    response = requests.get(BOOK_STORE_API + BOOKS_ENDPOINT)
    data = response.json()

    assert response.status_code == 200
    assert 'books' in data
    assert len(data['books']) == 8
    assert data['books'][0]['isbn'] == '9781449325862'


@pytest.mark.demoqa
def get_all_books_layer_tc(client):
    logging.info('start test with client')

    client.get_all_books()
    books = client.response_body

    assert client.response_status == 200
    assert len(books) == 8
    assert books[0].isbn == '9781449325862'


class UserTest:
    def register_tc(self, client):
        pass


@pytest.mark.demoqa
def is_authorized_user_tc(set_up_and_tear_down, auth_user):
    client = set_up_and_tear_down
    # cl = client()
    # set_up()
    # test_user = User(USER99_NAME, USER_PASS)
    auth_user.id = USER99_ID
    client.is_authorized(auth_user)
    logging.info(f'for user {auth_user.username} authorized {client.response_body}')
    client.get_user_info(auth_user)
    logging.info(f'for user {auth_user.username} info {client.response_body}')
    # tear_down()


@pytest.mark.demoqa
def generate_token_tc(client: DemoQaClient):
    test_user = User(USER99_NAME, USER_PASS, user_id=USER99_ID)
    token = client.generate_token(test_user)
    logging.info(f'user_token is {client.response_body} for user {test_user.username} {test_user.token}')
    assert token is not None
    user_info = client.get_user_info(test_user)
    logging.info(user_info)

@pytest.mark.demoqa
def register_and_delete_user_e2e_tc(client: DemoQaClient):
    user = User(USER_NAME, USER_PASS)
    assert not client.is_authorized(user)
    logging.info(f'{user.username} authorized {client.response_body}')
    assert client.error.message == 'User not found!'

    registered_user = client.register_user(user)
    logging.info(f'registered user {registered_user.username}{registered_user.id}')
    assert registered_user.username == user.username
    user.id = registered_user.id

    logging.info(f'after register {client.is_authorized(user)}')
    token = client.generate_token(user)
    assert token
    user.token = token

    assert client.is_authorized(user)
    client.delete_user(user)