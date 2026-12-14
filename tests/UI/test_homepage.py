import re
from playwright.sync_api import Page, expect


def test_orangehrm_homepage(page: Page):

    page.goto("https://opensource-demo.orangehrmlive.com/")

    expect(page).to_have_title(
        re.compile("OrangeHRM", re.IGNORECASE)
    )