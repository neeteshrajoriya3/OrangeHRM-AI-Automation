from pages.pim_page import PimPage

def test_add_employee(login_page):
    #Login to the application
    login_page.login("Admin", "admin123")
    # Create PIM page object
    pim=PimPage(login_page.page)
    # Navigate to PIM and Add Employee
    pim.navigate_to_pim()
    pim.navigate_to_add_employee()
    # Add employee details
    pim.add_employee("John", "M", "Doe")
    pim.verify_employee_created("John", "Doe")
    
