import pytest
from playwright.sync_api import Page, expect

test.describe.configure({ mode: 'parallel' });

# error case
def test_create_equipment_with_invalid_data(page: Page):
    page.goto("http://127.0.0.1:5000/ui/equipment")

    # Assert that no equipment is listed
    rows = page.locator("table tbody tr")
    expect(rows).to_have_count(1) # Only the header row should be present

    # fill form with invalid data
    page.get_by_role("textbox", name="Name").fill("")
    page.get_by_role("textbox", name="Category").fill("")
    page.get_by_role("spinbutton", name="Total Units").fill("")
    page.get_by_role("spinbutton", name="Price/Day").fill("")
    page.get_by_role("button", name="Add Equipment").click()

    # Assert that no equipment has been created 
    rows = page.locator("table tbody tr")
    expect(rows).to_have_count(1) # Only the header row should be present

# success case
def test_create_equipment_then_edit(page: Page):
    page.goto("http://127.0.0.1:5000/ui/equipment")

    # Assert that no equipment is listed
    rows = page.locator("table tbody tr")
    expect(rows).to_have_count(1) # Only the header row should be present

    # fill form to create equipment
    page.get_by_role("textbox", name="Name").fill("Canoe")
    page.get_by_role("textbox", name="Category").fill("Boat")
    page.get_by_role("spinbutton", name="Total Units").fill("5")
    page.get_by_role("spinbutton", name="Price/Day").fill("100.00")
    page.get_by_role("button", name="Add Equipment").click()

    # Assert that the equipment is listed
    rows = page.locator("table tbody tr")
    expect(rows).to_have_count(2) # Header row + 1 equipment row
    new_row = rows.nth(1)
    expect(new_row.locator("td").nth(1)).to_have_text("Canoe")
    expect(new_row.locator("td").nth(2)).to_have_text("Boat")
    expect(new_row.locator("td").nth(3)).to_have_text("5")
    expect(new_row.locator("td").nth(4)).to_have_text("5")
    expect(new_row.locator("td").nth(5)).to_have_text("0")
    expect(new_row.locator("td").nth(6)).to_have_text("$100.00")

    # Edit the equipment
    new_row.locator("td").nth(7).locator("button").nth(0).click()
    form = new_row.locator("td").nth(7).locator("dialog form")
    form.get_by_role("textbox", name="Name").fill("Kayak")
    form.get_by_role("textbox", name="Category").fill("Watercraft")
    form.get_by_role("spinbutton", name="Total Units").fill("6")
    form.get_by_role("spinbutton", name="Price").fill("120.00")
    form.get_by_role("button", name="Save Changes").click()

    # Assert that the equipment is updated
    rows = page.locator("table tbody tr")
    expect(rows).to_have_count(2) # Header row + 1 equipment row
    expect(rows.nth(1).locator("td").nth(1)).to_have_text("Kayak")
    expect(rows.nth(1).locator("td").nth(2)).to_have_text("Watercraft")
    expect(rows.nth(1).locator("td").nth(3)).to_have_text("6")
    expect(rows.nth(1).locator("td").nth(4)).to_have_text("5")
    expect(rows.nth(1).locator("td").nth(5)).to_have_text("0")
    expect(rows.nth(1).locator("td").nth(6)).to_have_text("$120.00")
