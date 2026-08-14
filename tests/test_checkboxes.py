from pages.checkboxes_page import CheckboxesPage

def test_checkbox_operations(driver):
    checkbox_page = CheckboxesPage(driver)
    checkbox_page.open()
    
    assert checkbox_page.is_checkbox_1_selected() is False
    assert checkbox_page.is_checkbox_2_selected() is True
    checkbox_page.toggle_checkbox_1()
    
    assert checkbox_page.is_checkbox_1_selected() is True
