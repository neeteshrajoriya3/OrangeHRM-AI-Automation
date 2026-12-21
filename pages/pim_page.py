
from playwright.sync_api import Page, expect


class PimPage:
    def __init__(self, page: Page):
        self.page = page
    def navigate_to_pim(self):
        self.page.get_by_text("PIM", exact=True).click()
    def search_employee(self, employee_name):
        # Open Employee List
        self.page.get_by_role(
            "link", name="Employee List"
        ).click()

        # Enter employee name
        employee_input = self.page.locator(
            "input[placeholder='Type for hints...']"
        ).first

        employee_input.fill(employee_name)

        # Select autocomplete suggestion
        suggestion = self.page.locator(
            ".oxd-autocomplete-option"
        ).filter(has_text=employee_name)

        expect(suggestion.first).to_be_visible()
        suggestion.first.click()

        # Click Search
        self.page.get_by_role(
            "button", name="Search"
        ).click()


    def verify_employee_in_search_results(self, first_name, last_name):

        rows = self.page.locator(
            ".oxd-table-body .oxd-table-row"
        )

        matching_row = rows.filter(
            has_text=first_name
        ).filter(
            has_text=last_name
        )

        expect(matching_row).to_be_visible()
    def search_non_existing_employee(self, employee_name):
        # Open Employee List
        self.page.get_by_role(
            "link", name="Employee List"
        ).click()

        # Enter employee name
        employee_input = self.page.locator(
            "input[placeholder='Type for hints...']"
        ).first

        employee_input.fill(employee_name)

        #Wait for autocomplete response
        no_records=self.page.get_by_role(
            "option",name="No Records Found"
        )
        expect(no_records).to_be_visible()
        #Click Search without selecting any suggestion
        self.page.get_by_role(
            "button", name="Search"
        ).click()
          
    def verify_no_employee_found(self):
      # Verify No Records Found message inside the results table
      no_records_message = self.page.locator(
        ".oxd-table-body span.oxd-text--span"
    )
      expect(no_records_message).to_have_text("No Records Found")
      # Verify that no employee rows exist
      rows = self.page.locator(
        ".oxd-table-body .oxd-table-row"
        )
      expect(rows).to_have_count(0)