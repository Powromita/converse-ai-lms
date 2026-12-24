import uuid

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys

ERROR_MESSAGES = [
    "Companion is required.",
    "Subject is required.",
    "Topic is required.",
    "Voice is required.",
    "Style is required.",
]


def open_builder(driver, wait, base_url):
    driver.get(f"{base_url}/companions/new")

    if "/sign-in" in driver.current_url:
        print("\nPlease sign in to Converse in Edge.")
        input("After signing in, press Enter here... ")
        driver.get(f"{base_url}/companions/new")

    wait.until(
        EC.visibility_of_element_located((By.TAG_NAME, "form"))
    )


def visible_error_texts(driver):
    # React Hook Form renders validation messages in FormMessage elements.
    return [
        element.text.strip()
        for element in driver.find_elements(By.CSS_SELECTOR, "[data-slot='form-message']")
        if element.is_displayed() and element.text.strip()
    ]


def fill_text_field(driver, name, value):
    field = driver.find_element(By.NAME, name)
    field.click()
    field.send_keys(Keys.CONTROL, "a")
    field.send_keys(Keys.BACKSPACE)
    field.send_keys(value)

    actual_value = field.get_attribute("value")
    assert actual_value == value, (
        f"Field '{name}' expected '{value}', but got '{actual_value}'"
    )


def choose_option(driver, label, option):
    # shadcn Select renders a button trigger and a listbox option.
    label_element = driver.find_element(
        By.XPATH, f"//label[normalize-space()='{label}']"
    )
    form_item = label_element.find_element(
        By.XPATH, "ancestor::*[@data-slot='form-item'][1]"
    )
    trigger = form_item.find_element(By.CSS_SELECTOR, "button[role='combobox']")

    trigger.click()
    driver.find_element(
        By.XPATH,
        f"//*[@role='option' and normalize-space()='{option}']",
    ).click()


def submit_form(driver):
    driver.find_element(
        By.XPATH,
        "//button[@type='submit' and contains(., 'Build Your Companion')]",
    ).click()


def test_empty_form_shows_required_field_errors(driver, wait, base_url):
    open_builder(driver, wait, base_url)
    submit_form(driver)

    for message in ERROR_MESSAGES:
        wait.until(
            lambda current_driver, expected=message:
            expected in visible_error_texts(current_driver)
        )

    actual_errors = visible_error_texts(driver)
    assert all(message in actual_errors for message in ERROR_MESSAGES)


def test_companion_can_be_created_with_valid_details(driver, wait, base_url):
    open_builder(driver, wait, base_url)

    unique_name = f"Selenium Test {uuid.uuid4().hex[:8]}"
    fill_text_field(driver, "name", unique_name)
    choose_option(driver, "Subject", "science")
    fill_text_field(driver, "topic", "Basic concepts of atoms")
    choose_option(driver, "Voice", "Male")
    choose_option(driver, "Style", "Casual")
    fill_text_field(driver, "duration", "5")

    submit_form(driver)

    # Successful creation redirects to /companions/<new-companion-id>.
    wait.until(lambda current_driver: "/companions/" in current_driver.current_url
               and "/companions/new" not in current_driver.current_url)
    assert "/companions/" in driver.current_url
