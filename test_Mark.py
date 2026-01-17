import pytest

@pytest.mark.sanity
def test_sanity():
    print("Sanity")


@pytest.mark.sanity
def test_sanity2():
    assert 2+2 == 4

@pytest.mark.xfail
def test_xfail():
    print("ALEENA")

@pytest.mark.skip
def test_skip():
    print("ALEENA")



