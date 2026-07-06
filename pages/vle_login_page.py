# import allure
# from selenium.webdriver.common.by import By
# from pages.base_page import BasePage
#
#
# class LoginPage(BasePage):
#     """
#     Page Object for Login Page
#     """
#
#     # Locators
#     LOGIN_BTN = (By.XPATH, "//span[text()='Login']")
#     EMAIL_ID = (By.ID, "CustomerEmail")
#     PWD_INPUT = (By.ID, "CustomerPassword")
#     SIGNIN_BTN = (By.XPATH, "//button[text()='Sign In']")
#
#     @allure.step("Click Login Button")
#     def click_login_button(self):
#         self.click(self.LOGIN_BTN)
#
#     @allure.step("Enter Email ID")
#     def enter_email_id(self, email):
#         self.send_keys(self.EMAIL_ID, email)
#
#     @allure.step("Enter Password")
#     def enter_pwd_id(self, password):
#         self.send_keys(self.PWD_INPUT, password)
#
#     @allure.step("Click Sign In Button")
#     def click_signin_btn(self):
#         self.click(self.SIGNIN_BTN)

from pages.base_page import BasePage
from time import sleep
class Login_Page(BasePage):
    Login_Btn = ('xpath','(//a[@title="Login"])[1]')
    Email_id = ('id',"input-email")
    Password = ('id',"input-password")
    login_page = ('xpath','//button[@type="submit"]')

    def __init__(self,driver):
        super().__init__(driver)

    def login_vle(self,emailid,password):
        self.logger.info(f'Attempting to login with the username:{emailid}')
        self.click(self.Login_Btn)
        self.click(self.Login_Btn)
        self.send_keys(self.Email_id,emailid)
        self.send_keys(self.Password,password)
        # self.click(self.login_page)
        sleep(30)



