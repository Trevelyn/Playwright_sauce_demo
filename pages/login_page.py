from pages.base import BasePage

class LoginPage(BasePage):
    USERNAME = "#user-name"  #ID SELECTOR
    PASSWORD = "#password"
    LOGINBUTTON = "#login-button"
    ERRORMESSAGE = "#login_button_container > div > form > div.error-message-container.error > h3"

    def __init__(self, page): #call the BasePage contrustor to pass page
        super().__init__(page)

    def open(self):
        self.navigation()

    def login(self, username, password):
        self.page.fill(self.USERNAME, username)
        self.page.fill(self.PASSWORD, password)
        self.page.click(self.LOGINBUTTON)

    def get_error_message(self):
        return self.page.inner_text(self.ERRORMESSAGE)    