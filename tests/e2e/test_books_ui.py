import pytest
from playwright.sync_api import Page

@pytest.fixture(scope="session")
def base_url():
    return "http://127.0.0.1:8000/ui"

def test_create_book_ui(page: Page, base_url):
    page.goto(base_url)

    page.fill('input[name="title"]', "UI Test Book")
    page.fill('input[name="author"]', "UI Tester")

    page.click('button#add-book')

    assert page.locator("text=UI Test Book").is_visible()
    assert page.locator("text=UI Tester").is_visible()
