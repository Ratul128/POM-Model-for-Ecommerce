import json
import os
import random
import requests
from Bitcommerz_Automation_Framework.pages_bitcommerz.signupPage_bitcommerz import Signup_page_bitcommerz
from Bitcommerz_Automation_Framework.utils_bitcmrz.helpers import wait_time

BASE_URL = os.getenv("BASE_URL")

def test_duplicate_phone_error_message(browser):
    """
    Test to verify that 'Phone already exist' error message is displayed
    when attempting to register with a duplicate phone number
    """
    # Load test data
    data = json.load(open("/Users/nurulamin/Desktop/Automation/AutomationBBT/Bitcommerz_Automation_Framework/data_bitcommerz/testdata.json"))["valid_user"]

    # Generate random user data for first registration
    response = requests.get("https://random-word-api.herokuapp.com/word")
    random_word = response.json()[0]
    random_name = f'{data["name"]} {random_word}'
    random_email = f'{data["email1"]}{random_word}{data["email2"]}'
    duplicate_phone = f'{data["phone"]}{random.randint(1000, 9999)}'  # This phone will be used for both attempts

    # FIRST REGISTRATION - Register user successfully with the phone number
    signup = Signup_page_bitcommerz(browser)
    signup.open(f"{BASE_URL}/auth/register")
    wait_time(3)
    signup.register_user(random_name, random_email, duplicate_phone, data["password"])
    wait_time(3)

    print(f"\n--- First Registration (Should Succeed) ---")
    print(f"User Name: {random_name}")
    print(f"User Email: {random_email}")
    print(f"User Phone: {duplicate_phone}")
    print(f"User Password: {data['password']}")

    # Verify first registration was successful
    assert data["name"] in signup.mouse_hover_on_user_name()
    print("First registration successful!")
    wait_time(3)

    # SECOND REGISTRATION - Try to register again with same phone but different email
    response2 = requests.get("https://random-word-api.herokuapp.com/word")
    random_word2 = response2.json()[0]
    random_name2 = f'{data["name"]} {random_word2}'
    random_email2 = f'{data["email1"]}{random_word2}{data["email2"]}'

    # Navigate back to registration page
    signup.open(f"{BASE_URL}/auth/register")
    wait_time(3)

    print(f"\n--- Second Registration Attempt (Should Fail) ---")
    print(f"User Name: {random_name2}")
    print(f"User Email: {random_email2}")
    print(f"User Phone: {duplicate_phone} (DUPLICATE)")
    print(f"User Password: {data['password']}")

    # Try to register with duplicate phone number
    signup.register_user(random_name2, random_email2, duplicate_phone, data["password"])
    wait_time(3)

    # Verify that error message is displayed
    error_message = signup.get_error_message()
    print(f"\n--- Error Message Check ---")
    print(f"Error message displayed: {error_message}")

    # Assert that the error message contains "Phone already exist"
    assert signup.is_error_message_displayed("Phone already exist"), \
        f"Expected error message 'Phone already exist' but got: {error_message}"

    print("\nTest Passed! Error message 'Phone already exist' is displayed correctly.")

    wait_time(3)
