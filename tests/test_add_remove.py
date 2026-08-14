from pages.add_remove_page import AddRemovePage

def test_add_remove_dynamic_elements(driver):
    add_remove_page = AddRemovePage(driver)
    add_remove_page.open()
    
    assert add_remove_page.is_delete_button_displayed() is False
    
    add_remove_page.click_add_element()
    
    assert add_remove_page.is_delete_button_displayed() is True
