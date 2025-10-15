class BasePage:
    BASE_URL = "https://www.saucedemo.com/"

    def __init__(self, page):
        self.page = page

    def navigation(self, path=""):
        self.page.goto(f"{self.BASE_URL}{path}")

       
    def fill(self, selector, text):
        self.page.fill(selector, text)

    def click(self, selector):
        self.page.click(selector) 

    def get_text(self, selector):
        self.page.text_content(selector)   