import json
import re
import requests
from bs4 import BeautifulSoup

url = "https://quotes.toscrape.com/js/"
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

# 尋找包含 var data 的 <script> 標籤
for script in soup.find_all("script"):
    if script.string and "var data =" in script.string:
        # 利用正則表達式擷取 JSON 陣列內容
        match = re.search(r"var data = (\[.*?\]);", script.string, re.DOTALL)
        if match:
            quotes_data = json.loads(match.group(1))
            for i, item in enumerate(quotes_data, 1):
                text = item["text"]
                author = item["author"]["name"]
                tags = item["tags"]
                
                print(f"{i}. {text}")
                print(f"   作者: {author} | 標籤: {', '.join(tags)}\n")