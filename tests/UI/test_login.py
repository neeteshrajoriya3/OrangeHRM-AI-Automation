from playwright.sync_api import expect


def test_login_page_is_displayed(login_page):

    login_page.verify_login_page()


def test_valid_login(login_page):

    login_page.login("Admin", "admin123")

    expect(
        login_page.page
    ).to_have_url("https://opensource-demo.orangehrmlive.com/web/index.php/dashboard/index")