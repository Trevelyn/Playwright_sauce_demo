from pages.base import BasePage

class CartPage(BasePage):
    ADDTOCARTBUTTON = "#add-to-cart-sauce-labs-backpack"
    REMOVEBUTTON = "#remove-sauce-labs-backpack"
    VIEWCART = "#shopping_cart_container > a"
    CART_BADGE = ".shopping_cart_badge"
    CARTITEM = ".cart_item"
    ITEM_NAME = ".inventory_item_name"


    def __init__(self, page): #call the BasePage contrustor to pass page
        super().__init__(page)

    def open(self):
        self.navigation("inventory.html")

    def add_to_cart(self):
        self.page.wait_for_selector(self.ADDTOCARTBUTTON)
        self.page.click(self.ADDTOCARTBUTTON)

    def remove_from_cart(self):
        self.page.wait_for_selector(self.REMOVEBUTTON)
        self.page.click(self.REMOVEBUTTON)     

    def view_cart(self):
        self.page.wait_for_selector(self.VIEWCART)
        self.page.click(self.VIEWCART) 

    def item_added(self):
        return self.page.locator(self.REMOVEBUTTON).is_visible()

    def item_remove(self):
        return self.page.locator(self.ADDTOCARTBUTTON).is_visible()

    def get_cart_count(self): #badge count
        if self.page.locator(self.CART_BADGE).is_visible():
            return int(self.page.inner_text(self.CART_BADGE))
        return 0   

    def get_cart_items(self):
        self.page.wait_for_selector(self.CARTITEM)
        items = self.page.locator(self.ITEM_NAME).all_inner_texts()
        return items      