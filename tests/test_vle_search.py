# import pytest
# import allure
#
# from pages.vle_search_page import Search_bar
# from tests.base_test import BaseTest
# from config.environment import Environment
#
# class Test_search(BaseTest):
#
#
#     def test_valid_search(self):
#         env=Environment('Vlebazaar')
#         self.driver.get(env.get_base_url())
#         search_ele = Search_bar(self.driver)
#         search_ele.search_bar("Nothing phone")
#
#         assert "Vlebazaar.in" in self.driver.page_source

# import allure

from config.environment import Environment
from pages.vle_search_page import Search_bar
from tests.base_test import BaseTest


# @allure.feature("Search")
# @allure.story("Valid Product Search")
class TestSearch(BaseTest):

    # @allure.title("Verify user can search for a valid product")
    def test_valid_search(self):

        env = Environment("Vlebazaar")
        self.driver.get(env.get_base_url())
        search = Search_bar(self.driver)
        search.search_bar("Nothing phone")

        assert "Nothing" in self.driver.page_source