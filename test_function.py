"""import pytest


@pytest.fixture(autouse=True, scope="function")
def setup():
    print("Open Browser")
    print("Login")

    yield
    print("Close Browser")"""


class Test_fix:
    def test_AddProduct(self):
        print("Add Product")

    def test_AddToCart(self):
        print("Add Product")

    def test_RemoveProduct(self):
        print("Remove Product")

    def test_RemoveFromCart(self):
        print("Remove Product")



