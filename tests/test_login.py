import time
from pages.login_page import LoginPage
from playwright.sync_api import expect


def test_valid_login(page):
    login = LoginPage(page)
    login.access_login_page()
    expect(page.get_by_role(
        "heading", name="Consentimento de Cookies: Sua")).to_be_visible(timeout=5000)
    login.button_accept.click()
    login.log_in(user='08000538695', password='unimed21', unit_value="3")
    expect(page.get_by_role("link", name="Geflux", exact=True)).to_be_visible()
    time.sleep(5)
