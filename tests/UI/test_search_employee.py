from pages.pim_page import PimPage

def test_search_employee(login_page):

    # Login
    login_page.login("Admin", "admin123")

    # Initialize PIM page
    pim = PimPage(login_page.page)

    # Navigate to PIM
    pim.navigate_to_pim()

    # Search employee
    pim.search_employee("Rahul")

    # Verify search result
    pim.verify_employee_in_search_results(
        "Rahul",
        "Das"
    )