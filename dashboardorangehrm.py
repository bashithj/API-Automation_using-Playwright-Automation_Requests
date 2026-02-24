

from pages import loginpage
from pages.loginorangehrm import LoginPageOrangeHRM
from components.navigation import navigations


class DashboardOrangeHRM:

    def __init__(self, page):
        self.page = page
        loginpage = LoginPageOrangeHRM(page)
        navigation = navigations(page)
        self.dashboard_title = page.locator(".oxd-topbar-header-title span h6")
        self.time_at_work = page.locator("div p.oxd-userdropdown-name")
        self.my_Actions = page.get_by_text("My Actions")


    def verify_dashboard_page(self):
        return self.dashboard_title.is_visible()
    
    def verify_the_dashboard_sections(self):
        return self.time_at_work.is_visible() and self.my_Actions.is_visible()
    
    def verify_time_at_work_section(self):
        return self.time_at_work.text_content()
    

    

    

    


   