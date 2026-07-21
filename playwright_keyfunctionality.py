from playwright.sync_api import sync_playwright
browser = sync_playwright().start().chromium.launch(headless=False) 
page = browser.new_page()

    #navigation
page.goto("https://www.accuweather.com")
page.screenshot(path="weather.png")

    #clicking
page.click("text=Hourly")   
page.screenshot(path="full_forecast.png")

#filling form
page.fill("input[name='q']", "Playwright")
page.press("input[name='q']", "Enter")
screenshot = page.screenshot(path="search_results.png")



#waiting for elements
page.wait_for_selector("text=Playright: Fast and reliable end-to-end testing for modern web apps")
page.screenshot(path="search_results_loaded.png")

    #extracting the data
title = page.title()
print(f"Page title: {title}")
browser.close()