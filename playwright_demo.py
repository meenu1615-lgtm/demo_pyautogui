from playwright.sync_api import sync_playwright
from datetime import datetime

URL = "https://www.accuweather.com/en/in/chennai/206671/weather-forecast/206671"

print("Starting script...")
print(datetime.now())

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)

    page = browser.new_page(viewport={"width": 1366, "height": 768})

    page.goto(URL, wait_until="load")

    page.wait_for_timeout(5000)

    print("Title:", page.title())
    print("Current URL:", page.url)

    page.screenshot(path="debug.png", full_page=True)

    with open("page.html", "w", encoding="utf-8") as f:
        f.write(page.content())

    # Print some text from the page
    print(page.locator("body").inner_text()[:1000])

    browser.close()
