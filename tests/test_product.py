import pytest

from pages.product import product


@pytest.mark.smoke

def test_product(page):
    t1 = product(page)
    t1.add_product()