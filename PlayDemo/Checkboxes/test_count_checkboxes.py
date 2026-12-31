from playwright.sync_api import Page, expect
import pytest
def test_count_checkboxes(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    page.wait_for_timeout(3000)

    label = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday']
    # Approach 1:

    checkboxes = page.locator('.form-check.form-check-inline label').all()
    count = 0
    print(checkboxes)  # list of webelements
    for i in checkboxes:
        text = i.text_content()
        if text in label:
            count+=1
    print("Total Check Box Count:",count)