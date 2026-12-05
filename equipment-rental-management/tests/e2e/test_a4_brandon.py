from playwright.sync_api import Page, expect

def test_creating_renter_then_deleting(page: Page):
    page.goto("http://127.0.0.1:5000/ui/renters")

    # Create a renter 
    page.locator('input[name="name"]').fill("John")
    page.locator('input[name="email"]').fill("John@gmail.com")

    # Submit changes
    page.get_by_role("button", name="Add Renter").click()

    # Verify if the row has been created
    renter_row = page.get_by_role("row").filter(has_text="John@gmail.com")
    expect(renter_row).to_be_visible()
    
    # Delete renter 
    renter_row.get_by_role("button", name="Delete").click()

    # Check if row has been deleted
    expect(renter_row).not_to_be_visible()

