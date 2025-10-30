from selenium.webdriver.common.by import By
from Bitcommerz_Automation_Framework.pages_bitcommerz.basePageBitcommerz import Base_page
from Bitcommerz_Automation_Framework.utils_bitcmrz.helpers import wait_time

class LoginPage_bitcmrz(Base_page):
    email_locator=(By.XPATH,'//*[@id="__next"]/div/main/div/div/form/div[1]/div/input')
    password_locator=(By.XPATH,"//input[@placeholder='Password']")
    login_button=(By.XPATH,'//*[@id="__next"]/div/main/div/div/form/button')

    def login_user(self,email,password):
        #self.open("https://shodaipati.bitcommerz.store/auth/login?")
        self.type(self.email_locator,email)
        wait_time(3)

        self.type(self.password_locator,password)
        self.click(self.login_button)

'''obj2=LoginPage_bitcmrz()
obj2.login_user("ratul1234@gmail.com","ratul1234")'''