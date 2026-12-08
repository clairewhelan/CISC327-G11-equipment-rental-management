from playwright.sync_api import Page, expect

def test_creating_renter_then_deleting(page: Page):
    page.goto("http://127.0.0.1:5000/ui/renters")

    # Create a renter 
    page.get_by_role("textbox", name="Name").fill("John")
    page.get_by_role("textbox", name="Email").fill("John@gmail.com")

    # Submit changes
    page.get_by_role("button", name="Add Renter").click()

    # Verify if the row has been created
    renter_row = page.get_by_role("row").filter(has_text="John@gmail.com")
    expect(renter_row).to_be_visible()
    
    # Delete renter 
    renter_row.get_by_role("button", name="Delete").click()

    # Check if row has been deleted
    expect(renter_row).not_to_be_visible()

def test_checkout_equipment_with_invalid_renter(page: Page):
    page.goto("http://127.0.0.1:5000/ui/equipment")
    # Create equipment 
    page.get_by_role("textbox", name="Name").fill("Canoe")
    page.get_by_role("textbox", name="Category").fill("Boat")
    page.get_by_role("spinbutton", name="Total Units").fill("10")
    page.get_by_role("spinbutton", name="Price/Day").fill("25.00")

    # Add equipment 
    page.get_by_role("button", name="Add Equipment").click()
    
    equipment_row = page.get_by_role("row").filter(has_text="Canoe")
    expect(equipment_row).to_be_visible()

    # Get equipment id 
    equipment_id = equipment_row.locator("td").nth(0).inner_text()

    page.goto("http://127.0.0.1:5000/ui/rentals")
    # Create rental 
    page.get_by_role("spinbutton", name="Equipment ID").fill(str(equipment_id))
    page.get_by_role("spinbutton", name="Renter ID").fill("-999")

    # Attempt to submit
    page.get_by_role("button", name="Check Out").click()

    # Check if the table remains empty
    expect(page.locator("table td")).to_have_count(0)