import allure
from pages.login_page import LoginPage
from tests.base_test import BaseTest
from config.environment import Environment


@allure.feature("Login")
class Test_Login(BaseTest):

    @allure.story("Successful Login")
    def test_successful_login(self):

        env = Environment("Vlebazaar")

        self.driver.get(env.get_base_url())

        login = LoginPage(self.driver)

        login.click_login_button()
        login.enter_email_id(env.get_username())
        login.enter_pwd_id(env.get_password())
        login.click_signin_btn()

        assert "Vlebazaar" in self.driver.title