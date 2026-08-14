from pages.dropdown_page import DropdownPage

def test_dropdown_selection(driver):
    dropdown_page = DropdownPage(driver)
    dropdown_page.open()
    
    assert "Please select an option" in dropdown_page.get_selected_option_text()
    
    dropdown_page.select_option_by_text("Option 1")
    
    assert dropdown_page.get_selected_option_text() == "Option 1"
