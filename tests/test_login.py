from pages.login_page import LoginPage

def test_success_login(page):
    loginpage = LoginPage(page)
    loginpage.open()
    loginpage.login("standard_user", "secret_sauce")

    page.wait_for_url("**/inventory.html")

    assert "inventory.html" in page.url, "User should beredirected to inventory page"

    print("Successful login, test pass")

def test_failed_login(page):
    loginpage =LoginPage(page)
    loginpage.open()
    loginpage.login("p", "p")

    error_text = loginpage.get_error_message()
    assert "Epic sadface" in error_text