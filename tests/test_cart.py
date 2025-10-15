from pages.cart_page import CartPage

def test_cart_added_successfully(login):
    cart = CartPage(login)
    cart.open()

    cart.add_to_cart()
    assert cart.item_added()
    assert cart.get_cart_count() == 1

    cart.remove_from_cart()
    assert cart.item_remove()
    assert cart.get_cart_count() == 0

    cart.view_cart()
    items = cart.get_cart_items()
    expected_items = []
    assert "cart.html" in cart.page.url, "User should be redirected to cart page"

    for item in expected_items:
        assert item in items, f"{item} missing in cart. Found: {items}"

    
