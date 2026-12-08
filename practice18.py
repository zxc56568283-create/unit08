import csv
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

# 1. 啟動 Chrome 瀏覽器
driver = webdriver.Chrome()

try:
    url = "https://www.cwa.gov.tw/V8/C/W/County/County.html?CID=63"
    driver.get(url)

    wait = WebDriverWait(driver, 15)

    # 2. 等待並抓取縣市名稱（例如：臺北市）
    # 網頁左上角標題顯示為「縣市預報 - 臺北市」，透過 split 取出縣市名稱
    title_el = wait.until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "h2.main-title"))
    )
    county_name = title_el.text.split("-")[-1].strip()

    # 3. 等待並抓取三個時段的卡片區塊（例如：今日白天、今晚明晨、明日白天）
    cards = wait.until(
        EC.presence_of_all_elements_located(
            (By.CSS_SELECTOR, "ul.cube_box > li, div.three_days > div, .Forecast-box li")
        )
    )

    results = []

    # 只取前三個時段卡片
    for card in cards[:3]:
        # 取得卡片內所有非空文字行，通常依序為：[時段名稱, 溫度區間, 降雨機率, 體感描述]
        lines = [line.strip() for line in card.text.split("\n") if line.strip()]

        if len(lines) >= 2:
            period = lines[0]  # 第一行：時段名稱（以網頁顯示為準）
            # 尋找包含「°C」或「~」的溫度行
            temp = next((x for x in lines if "°C" in x or "~" in x or "-" in x), "")
            # 最後一行通常為體感描述（例如：舒適、稍有寒意、悶熱）
            comfort = lines[-1]

            results.append([county_name, period, temp, comfort])

    # 4. 存成 CSV 檔（使用 utf-8-sig 確保 Excel 開啟不亂碼）
    filename = "cwa_county_forecast.csv"
    with open(filename, mode="w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow(["縣市", "時段", "溫度", "體感描述"])
        writer.writerows(results)

    print(f"爬取完成！共取得 {len(results)} 筆時段資料，已儲存為 {filename}")
    for row in results:
        print(row)

finally:
    # 5. 關閉瀏覽器
    driver.quit()