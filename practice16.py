import requests

# 加上 User-Agent 模擬一般瀏覽器，避免被維基百科等網站直接擋掉 (403 Forbidden)
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

# 定義三個測試目標：(網站名稱, 網址, 畫面上看得到的關鍵字)
targets = [
    ("維基百科（臺南市）", "https://zh.wikipedia.org/zh-tw/%E8%87%BA%E5%8D%97%E5%B8%82", "臺南市"),
    ("政府資料開放平臺", "https://data.gov.tw/dataset/8316", "自來水生活用水量統計"),
    ("交通部中央氣象署", "https://www.cwa.gov.tw/V8/C/", "36小時天氣預報")
]

for name, url, keyword in targets:
    print(f"正在測試：{name}")
    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.encoding = "utf-8"  # 確保中文不會變亂碼
        
        if keyword in response.text:
            print(f"  [抓得到] 原始 HTML 中包含「{keyword}」 -> 非純 JS 動態渲染\n")
        else:
            print(f"  [抓不到] 原始 HTML 中找不到「{keyword}」 -> 由 JavaScript 動態產生\n")
            
    except Exception as e:
        print(f"  [連線失敗] 錯誤原因：{e}\n")