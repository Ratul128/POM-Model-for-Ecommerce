import json
import os
import random
import requests
from Bitcommerz_Automation_Framework.pages_bitcommerz.signupPage_bitcommerz import Signup_page_bitcommerz
from Bitcommerz_Automation_Framework.utils_bitcmrz.helpers import wait_time

BASE_URL = os.getenv("BASE_URL")

def test_duplicate_phone_simple(browser):
    """
    Simple test to verify 'Phone already exist' error message
    Uses a known existing phone number for testing
    """
    # Load test data
    data = json.load(open("/Users/nurulamin/Desktop/Automation/AutomationBBT/Bitcommerz_Automation_Framework/data_bitcommerz/testdata.json"))["valid_user"]

    # Use a phone number that already exists in the system
    # Replace with an actual existing phone number in your system
    existing_phone = "8801686557297"  # Update this with a phone that already exists

    # Generate random email and name
    response = requests.get("https://random-word-api.herokuapp.com/word")
    random_word = response.json()[0]
    random_name = f'{data["name"]} {random_word}'
    random_email = f'{data["email1"]}{random_word}{data["email2"]}'

    print(f"\n--- Registration Attempt with Existing Phone ---")
    print(f"User Name: {random_name}")
    print(f"User Email: {random_email}")
    print(f"User Phone: {existing_phone} (EXISTING)")
    print(f"User Password: {data['password']}")

    # Navigate to registration page
    signup = Signup_page_bitcommerz(browser)
    signup.open(f"{BASE_URL}/auth/register")
    wait_time(2)

    # Try to register with existing phone number
    signup.register_user(random_name, random_email, existing_phone, data["password"])
    wait_time(3)

    # Get and verify error message
    error_message = signup.get_phone_error_message()
    print(f"\n--- Error Message Check ---")
    print(f"Error message displayed: {error_message}")

    # Assert that the error message contains "Phone already exist"
    assert signup.is_error_message_displayed("Phone already exist"), \
        f"Expected error message 'Phone already exist' but got: {error_message}"
    wait_time(3)

    print("\nTest Passed! Error message 'Phone already exist' is displayed correctly.")