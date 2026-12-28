from playwright.sync_api import Page, expect




def test_input_box(page:Page):
    page.goto("https://demowebshop.tricentis.com/register")
    page.wait_for_timeout(3000)
    # Input Boxes
    firstname = page.locator("#FirstName")
    expect(firstname).to_be_visible()
    firstname.fill("Chandana")
    page.wait_for_timeout(2000)
    value = firstname.input_value()
    print(value)
    page.wait_for_timeout(3000)






