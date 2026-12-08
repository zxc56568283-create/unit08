import csv
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

# 1. 啟動 Chrome 瀏覽器（Selenium 4.6+ 會自動管理 ChromeDriver，無須手動下載驅動）
driver = webdriver.Chrome()

try:
    url = "https://quotes.toscrape.com/js/"
    driver.get(url)

    # 2. 顯式等待：確保 JavaScript 已經把 class="quote" 的區塊渲染出來
    wait = WebDriverWait(driver, 10)
    quotes = wait.until(
        EC.presence_of_all_elements_located((By.CLASS_NAME, "quote"))
    )

    results = []

    # 3. 逐一解析每句名言、作者與標籤
    for q in quotes:
        text = q.find_element(By.CLASS_NAME, "text").text
        author = q.find_element(By.CLASS_NAME, "author").text

        # 抓取該名言下的所有標籤並用全形分號「；」串接
        tag_elements = q.find_elements(By.CLASS_NAME, "tag")
        tags = "；".join([tag.text for tag in tag_elements])

        results.append([text, author, tags])

    # 4. 存成 CSV 檔（使用 utf-8-sig 編碼，確保用 Excel 直接開啟不會變亂碼）
    filename = "unit_08_quotes_js_page_1.csv"
    with open(filename, mode="w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow(["名言", "作者", "標籤"])  # 寫入欄位標題
        writer.writerows(results)

    print(f"爬取完成！共取得 {len(results)} 筆資料，已儲存為 {filename}")

finally:
    # 5. 關閉瀏覽器釋放資源
    driver.quit()