from playwright.sync_api import sync_playwright, expect

def run_verification():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # Navigate to the home page
        page.goto("http://127.0.0.1:5000/")

        # Expect the main heading to be visible
        expect(page.get_by_role("heading", name="Business Name Generator")).to_be_visible()

        # Select 'Spa' from the dropdown
        page.get_by_label("Select a business type:").select_option("spa")

        # Click the generate button
        page.get_by_role("button", name="Generate Names").click()

        # Expect the results page heading to be visible
        expect(page.get_by_role("heading", name="Generated Names for Spa")).to_be_visible()

        # Expect the list of names to be present
        expect(page.locator("ul > li")).to_have_count(10)

        # Take a screenshot
        page.screenshot(path="jules-scratch/verification/verification.png")

        browser.close()

if __name__ == "__main__":
    run_verification()