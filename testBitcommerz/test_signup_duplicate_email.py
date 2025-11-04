import json
import os
import random
import requests
from Bitcommerz_Automation_Framework.pages_bitcommerz.signupPage_bitcommerz import Signup_page_bitcommerz
from Bitcommerz_Automation_Framework.utils_bitcmrz.helpers import wait_time

BASE_URL = os.getenv("BASE_URL")

def test_duplicate_email_error_message(browser):
    """
    Test to verify that 'Email already exist' error message is displayed
    when attempting to register with a duplicate Email
    """
    # Load test data
    data = json.load(open("/Users/nurulamin/Desktop/Automation/AutomationBBT/Bitcommerz_Automation_Framework/data_bitcommerz/testdata.json"))["valid_user"]

    # Generate random user data for first registration
    response = requests.get("https://random-word-api.herokuapp.com/word")
    random_word = response.json()[0]
    random_name = f'{data["name"]} {random_word}'
    duplicate_email = f'{data["email1"]}{random_word}{data["email2"]}'
    random_phone = f'{data["phone"]}{random.randint(1000, 9999)}'

    # FIRST REGISTRATION - Register user successfully with the email
    signup = Signup_page_bitcommerz(browser)
    signup.open(f"{BASE_URL}/auth/register")
    wait_time(3)
    signup.register_user(random_name, duplicate_email, random_phone, data["password"])
    wait_time(3)

    print(f"\n--- First Registration (Should Succeed) ---\n User Name: {random_name}\n User Email: {duplicate_email}\n User Phone: {random_phone}\n User Password: {data['password']}")

    # Verify first registration was successful
    assert data["name"] in signup.mouse_hover_on_user_name()
    print("First registration successful!")
    wait_time(3)

    # SECOND REGISTRATION - Try to register again with same phone but different email
    response2 = requests.get("https://random-word-api.herokuapp.com/word")
    random_word2 = response2.json()[0]
    random_name2 = f'{data["name"]} {random_word2}'
    random_phone2 = f'{data["phone"]}{random.randint(1000, 9999)}'

    # Navigate back to registration page
    signup.open(f"{BASE_URL}/auth/register")
    wait_time(3)

    print(f"\n--- Second Registration Attempt (Should Fail) ---\n User Name: {random_name2}\n User Email: {duplicate_email}\n User Phone: {random_phone} (DUPLICATE)\n User Password: {data['password']}")

    # Try to register with duplicate phone number
    signup.register_user(random_name2, duplicate_email, random_phone2, data["password"])
    wait_time(3)

    # Verify that error message is displayed
    email_error_message = signup.get_email_error_message()
    print(f"\n--- Error Message Check ---\n Error message displayed: {email_error_message}")

    # Assert that the error message contains "Phone already exist"
    assert signup.is_email_error_message_displayed("Email already exist"), \
        f"Expected error message 'Email already exist' but got: {email_error_message}"

    print("\nTest Passed! Error message 'Email already exist' is displayed correctly.")

    wait_time(3)
