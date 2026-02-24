from components.navigation import navigations


class AdminOrangeHRM:

    def __init__(self, page):
        # Initialize with the Playwright page object
        self.page = page

        # Initialize navigation component
        self.nav_component = navigations(self.page)

        # Locator for Admin section verification
        self.admin_section_locator = page.locator("//div/span/h6[text()='Admin']")

        # Locators for Admin section-> User Management-> Users
        self.user_management_tab = page.locator("//span[@class='oxd-topbar-body-nav-tab-item'][text()='User Management ']")
        self.users_option = page.locator("a.oxd-topbar-body-nav-tab-link")
        self.add_user_button = page.locator("//button[@type='button'][@class='oxd-button oxd-button--medium oxd-button--secondary']")
        self.employee_name_field = page.get_by_placeholder("Type for hints...")


    def go_to_admin_section(self):
        self.nav_component.navigate_to_admin()
        self.page.wait_for_load_state()

    def verify_admin_section(self):
        self.admin_section_locator.wait_for(state="visible")
        assert self.admin_section_locator.is_visible(), "Admin section is not visible"

    def navigate_to_admin_user_management_users_tab(self):
        self.user_management_tab.click()
        self.users_option.click()
        self.page.wait_for_load_state()

    def adding_user(self):
        self.add_user_button.click()
        self.page.wait_for_load_state()
        self.employee_name_field.fill("John Smith")
        




    
