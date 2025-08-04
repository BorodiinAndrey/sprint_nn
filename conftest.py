import pytest

from helper.helper_user import create_user_email, create_user_password


@pytest.fixture()
def user_payload():
    password = create_user_password()

    return {
        "email": create_user_email(),
        "password": password,
        "submitPassword": password
    }
