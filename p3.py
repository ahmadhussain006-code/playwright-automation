from playwright.sync_api import sync_playwright, expect

def test_automation_practice():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        # Step 2: Navigate to the URL
        page.goto("https://rahulshettyacademy.com/AutomationPractice/")

        # Step 3: Select radio button with value "radio3"
        radio3 = page.locator('input[type="radio"][value="radio3"]')
        radio3.wait_for(state="visible")
        radio3.check()

        # Step 4: Enter "hussain" in the text input field (id="name")
        name_input = page.locator('#name')
        name_input.wait_for(state="visible")
        name_input.fill("hussain")

        # Step 5: Validate radio button is selected
        assert radio3.is_checked(), "Radio button with value 'radio3' should be selected."

        # Step 6: Validate text field contains "hussain"
        assert name_input.input_value() == "hussain", "Text field should contain 'hussain'."

        # Step 7: Take screenshot
        #page.screenshot(path="automation_practice_screenshot.png")
       # page.screenshot(path="D:/screenshots/automation_practice_screenshot.png")
       # page.wait_for_timeout(3000)

        # Step 8: Close browser
        browser.close()


if __name__ == "__main__":
    test_automation_practice()

