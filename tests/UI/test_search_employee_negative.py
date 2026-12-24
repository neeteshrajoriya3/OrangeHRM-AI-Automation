from pages.pim_page import PimPage

def test_search_non_existing_employee(login_page):
    #login to application
    login_page.login("Admin", "admin123")

    #initialize PIM page
    pim=PimPage(login_page.page)
    #navigate to PIM
    pim.navigate_to_pim()
    #search for non-existing employee
    pim.search_non_existing_employee("Dmark Henry")
    #verify that no records found
    pim.verify_no_employee_found()