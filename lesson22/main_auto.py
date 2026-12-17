import logging

import pytest

from models import User
from constants import USER_NAME, USER_PASS


# from pytest import

@pytest.fixture
def own_fixture():
    return "Hello world"


@pytest.mark.manual
def first_tc(request, own_fixture):
    logging.info(f'test name {request.node.name}')
    logging.info(f'fixture result {own_fixture}')
    # request()
    assert True

@pytest.mark.regression
def second_tc():
    assert True

