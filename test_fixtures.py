import pytest

@pytest.fixture(autouse=True)

def setUp():
        print("Open Browser") #setup
        print("Login")

        yield #teardown

        print("Close Browser")

def testAddproduct(): #Logic /testcases
    print("product added")

def testAddToCart():
    print("Add To cart")

def testDisplay():
    print("Display")

def testProductDisplay():
    print("Product display")

def testCheckout():
    print("Product Checkout")

def testLogout():
    print("Logout")

def testAlert():
    print("Alert")

def testEmail():
    print("Email")

def testSMS():
    print("SMS")

def testCheck():
    assert 1+1 == 3

def testAleena():
    print("Aleena")



