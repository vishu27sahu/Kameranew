import pytest

from pages import login


@pytest.mark.smoke

def test_login(page):
    l1 = login(page)
    l1.login_click()