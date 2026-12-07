from app import store
import pytest
from playwright.sync_api import Page

@pytest.fixture(scope="function", autouse=True)
def before_each(page: Page):
    store.reset()
    page.reload()

    yield