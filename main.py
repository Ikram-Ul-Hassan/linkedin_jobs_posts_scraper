import sys
import time
import random
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import (
    TimeoutException,
    StaleElementReferenceException,
    ElementClickInterceptedException,
    MoveTargetOutOfBoundsException,
    NoSuchElementException,
)
from .driver import init_stealth_driver, login_with_cookies
from .posts import scrape_posts
from .jobs import scrape_jobs

def main():
    driver = None
    try:
        # --- Initialize driver ---
        driver = init_stealth_driver(headless=False)

        # --- Cookies path input ---
        # removing "" from input
        cookies_file = input("Enter path to LinkedIn cookies JSON file: ").replace('"', '').strip()
        try:
            driver = login_with_cookies(driver, cookies_file)
            print("✅ Logged in using cookies.")
            time.sleep(random.uniform(5, 8))
        except Exception as e:
            print(f"❌ Failed to login with cookies file '{cookies_file}': {e}")
            return

        # --- Main scraping options ---
        choice = input("What do you want to scrape? (1) Jobs (2) Posts): ").strip()

        if choice == "2":
            keyword = input("Enter keyword for posts (e.g., 'software engineer'): ").strip()
            date_range = input("Enter date range (past-24h, past-week, past-month): ").strip()

            print(f"🔎 Searching posts for '{keyword}' ({date_range})...")
            posts_data = []
            try:
                posts_data = scrape_posts(driver, keyword, date_range)
                print(f"✅ Scraped {len(posts_data)} post(s).")
            except KeyboardInterrupt:
                print("\n⏹ Scraping interrupted by user. Saving partial data...")
            except Exception as e:
                print(f"❌ Error scraping posts: {e}")

        elif choice == "1":
            keyword = input("Enter job keyword (e.g., 'software engineer'): ").strip()
            location = input("Enter job location (e.g., 'usa'): ").strip()
            try:
                days = int(input("Enter days filter (1 = last 24h, 7 = last week): ").strip())
            except ValueError:
                print("⚠ Invalid days input, defaulting to 7.")
                days = 7

            print(f"🔎 Searching jobs for '{keyword}' in '{location}' (last {days} day(s))...")
            jobs_data = []
            try:
                jobs_data = scrape_jobs(driver, keyword, location, days)
                print(f"✅ Scraped {len(jobs_data)} job(s).")
            except KeyboardInterrupt:
                print("\n⏹ Scraping interrupted by user. Saving partial data...")
            except Exception as e:
                print(f"❌ Error scraping jobs: {e}")

        else:
            print("⚠ Invalid choice, exiting.")

    except Exception as e:
        print(f"❌ Fatal error in main execution: {e}")

    finally:
        if driver:
            try:
                driver.quit()
                print("🚪 Driver closed.")
            except Exception:
                pass

if __name__ == "__main__":
    # exe safe entrypoint
    try:
        main()
    except Exception as e:
        print(f"❌ Unexpected crash: {e}")
        sys.exit(1)

    # prevent auto-close on double-click
    input("\nPress Enter to exit...")
