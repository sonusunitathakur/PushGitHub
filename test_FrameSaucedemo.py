import time
from playwright.sync_api import Page

def test_saucedemo(playwright):
    browser=playwright.chromium.launch(headless=False)
    context =browser.new_context()
    page=context.new_page()
    page.goto("https://www.saucedemo.com/")

    username=page.locator("#user-name")
    username.fill("standard_user")
    time.sleep(2)

    password=page.locator("[name='password']")
    password.fill("secret_sauce")
    time.sleep(2)

    menubutton=page.locator("#login-button")
    menubutton.click()
    time.sleep(2)

    limelight=page.locator("[name='add-to-cart-sauce-labs-bike-light']")
    limelight.click()
    time.sleep(2)

    cart=page.locator(".shopping_cart_link")
    cart.click()
    time.sleep(2)

    gettext=page.get_by_text("Sauce Labs Bike Light").text_content()
    print("the got name is ",gettext)
    time.sleep(2)


    browser.close()


