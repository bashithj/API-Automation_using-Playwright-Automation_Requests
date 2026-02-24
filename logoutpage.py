class logoutpage:
    page = None
    logout_btn = None

    def __init__(self, page):
        self.page = page
        self.logout_btn = self.page.locator("//div[@class='wp-block-group']//a")

    
    def click_logout(self):
        self.logout_btn.click()

    def is_logout_button_visible(self):
        return self.logout_btn.is_visible()

    def logout_successful(self):
        return self.page.get_by_text("Test login")
    