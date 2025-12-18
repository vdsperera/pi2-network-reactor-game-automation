import time
import logging
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


# ----------------------------------------------------
# Defining Variables
# ----------------------------------------------------

URL = "https://portal.pi2.network/reactor"

PROFILE_PATH = "C:/Activities/Chrome_Profiles"
PROFILE_NAME = "Seleneium"

XPATH_BUTTON_1 = (
    "//div[contains(@class, 'hidden lg:grid lg:grid-cols-3 gap-6')]"
    "//div[contains(@class, 'text-center')]//button"
)

XPATH_BUTTON_2 = (
    "//div[contains(@class,'hidden lg:grid lg:grid-cols-3 gap-6')]"
    "//div[contains(@class,'text-center space-y-6 max-w-md w-full')]//button"
)

XPATH_TARGET_COLOR = (
    "//div[contains(@class, 'hidden lg:grid lg:grid-cols-3 gap-6')]"
    "//div[contains(@class, 'w-16 h-16 relative')]//img"
)

TARGET_SPIN_COLOR = (
    "//div[contains(@class, 'hidden lg:grid lg:grid-cols-3 gap-6')]"
    "//div[contains(@class, 'relative w-14 h-14')]/img[contains(@alt, '{color}')]"
)



# ----------------------------------------------------
# Configuring Logging
# ----------------------------------------------------

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
    )


# ----------------------------------------------------
# Configuring Selenium
# ----------------------------------------------------

chrome_options = Options()
chrome_options.add_experimental_option("detach", True)
chrome_options.add_argument(fr"--user-data-dir={PROFILE_PATH}")
chrome_options.add_argument(fr"--profile-directory={PROFILE_NAME}")


# ----------------------------------------------------
# Initializing The Browser
# ----------------------------------------------------

def start_browser():
    logging.info(f"Launching the web browser and go the website: {URL}")

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=chrome_options
    )
    driver.get(URL)
    return driver


# ----------------------------------------------------
# Start The Game
# ----------------------------------------------------

def start_game():
    logging.info("Attempting to start the game..")

    for xpath in (XPATH_BUTTON_1, XPATH_BUTTON_2):
        try:
            WebDriverWait(driver, 5).until(
                EC.presence_of_element_located((By.XPATH, xpath))
            )
            logging.info(f"Start button found: {xpath}")

            btn = WebDriverWait(driver, 15).until(
                EC.element_to_be_clickable((By.XPATH, xpath))
            )
            driver.execute_script("arguments[0].click();", btn)
            logging.info("Game start button clicked.")
            return  # success → exit function
        except Exception:
            continue
    
    logging.error("❌ Could not find any game start buttons.")


# ----------------------------------------------------
# Get Target Color
# ----------------------------------------------------

def get_target_color():
    pass


# ----------------------------------------------------
# Find And Click On Target Spin Color Button
# ----------------------------------------------------

def find_and_click_target_spin_color_button():
    pass


# ----------------------------------------------------
# Continuing Target Spin Color Button Clicks
# ----------------------------------------------------

def loop_target_spin_color_button_click():
    pass


# ----------------------------------------------------
# Main
# ----------------------------------------------------

if __name__ == "__main__":
    pass