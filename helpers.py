from selenium import webdriver

class Browsers:
    @staticmethod
    def create_browser(browser_name):
        if browser_name == "firefox":
            return webdriver.Firefox()
        elif browser_name == "chrome":
            return webdriver.Chrome()
        else:
            raise ValueError(f"Browser not supported: {browser_name}")