
class LoginPageOrangeHRM:
    page = None
    username_input = None
    password_input = None
    login_button = None
    login_text = None
    dashboard_title = None

    def __init__(self, page):
        self.page = page
        self.username_input = page.locator("input[name='username']")
        self.password_input = page.locator("input[name='password']")
        self.login_button = page.locator("button[type='submit']")
        self.login_text = page.locator(".orangehrm-login-slot h5")
        

    def navigate(self,url):
        self.page.goto(url)

    def verify_login_page(self):
        return self.login_text.is_visible()

    def login(self, username, password):
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()

      

    