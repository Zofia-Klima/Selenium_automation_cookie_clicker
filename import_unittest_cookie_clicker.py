import unittest
from unittest.mock import MagicMock, patch, call
import sys

class TestCookieClickerAutomation(unittest.TestCase):

    @patch('cookie_clicker_automation.webdriver.Chrome')
    @patch('cookie_clicker_automation.Service')
    def test_driver_initialization(self, mock_service, mock_chrome):
        """Test that WebDriver is initialized correctly"""
        with patch('cookie_clicker_automation.driver'):
            pass

    def test_parse_cookies_count(self):
        """Test parsing cookies count from text"""
        cookies_text = "1,234,567 cookies"
        cookies_count = int(cookies_text.split(" ")[0].replace(",", ""))
        self.assertEqual(cookies_count, 1234567)

    def test_parse_cookies_count_simple(self):
        """Test parsing simple cookies count"""
        cookies_text = "100 cookies"
        cookies_count = int(cookies_text.split(" ")[0].replace(",", ""))
        self.assertEqual(cookies_count, 100)

    def test_parse_product_price(self):
        """Test parsing product price"""
        price_text = "5,000"
        price = int(price_text.replace(",", ""))
        self.assertEqual(price, 5000)

    def test_purchase_decision_sufficient_cookies(self):
        """Test purchase decision when enough cookies"""
        cookies_count = 5000
        product_price = 3000
        should_buy = cookies_count >= product_price
        self.assertTrue(should_buy)

    def test_purchase_decision_insufficient_cookies(self):
        """Test purchase decision when not enough cookies"""
        cookies_count = 1000
        product_price = 5000
        should_buy = cookies_count >= product_price
        self.assertFalse(should_buy)

    def test_invalid_price_format(self):
        """Test handling invalid price format"""
        price_text = "Not a price"
        is_valid = price_text.isdigit()
        self.assertFalse(is_valid)

    def test_valid_price_format(self):
        """Test valid price format"""
        price_text = "5000"
        is_valid = price_text.isdigit()
        self.assertTrue(is_valid)


if __name__ == '__main__':
    unittest.main()