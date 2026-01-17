import pytest


@pytest.fixture(autouse=True, scope="function")
def setup():
    print("Open Browser")
    print("Login")

    yield
    print("Close Browser")