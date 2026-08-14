from pages.alerts_page import AlertsPage

def test_successful_javascript_alert(driver, config):
    alerts_page = AlertsPage(driver)
    alerts_page.open(config["base_url"])

    alerts_page.click_js_alert_button()

    alerts_page.accept_javascript_alert()
    
    actual_message = alerts_page.get_result_text()
    assert "You successfully clicked an alert" in actual_message
