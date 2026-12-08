"""Creates a configured Chrome or Firefox WebDriver.
Selenium 4.6+ downloads the matching driver automatically (Selenium Manager)."""
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions

from utils import config

SUPPORTED = ("chrome", "firefox")


def create_driver(browser: str = "chrome", headless: bool = False):
    browser = browser.lower().strip()
    if browser == "chrome":
        opts = ChromeOptions()
        opts.page_load_strategy = "eager"  # do not wait for slow ad scripts
        opts.add_argument("--window-size=1920,1080")
        opts.add_argument("--disable-notifications")
        if headless:
            opts.add_argument("--headless=new")
        driver = webdriver.Chrome(options=opts)
    elif browser == "firefox":
        opts = FirefoxOptions()
        opts.page_load_strategy = "eager"
        if headless:
            opts.add_argument("-headless")
        driver = webdriver.Firefox(options=opts)
        driver.set_window_size(1920, 1080)
    else:
        raise ValueError(f"Unsupported browser '{browser}'. Use one of {SUPPORTED}.")
    driver.set_page_load_timeout(config.page_load_timeout())
    driver.implicitly_wait(0)  # only explicit waits are used
    return driver


def browser_info(driver) -> str:
    """Browser name and version, for logs and for recording the test environment."""
    caps = driver.capabilities
    return f"{caps.get('browserName')} {caps.get('browserVersion')}"
