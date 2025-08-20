#BeautifulSoup HTML 解析實戰

import requests
from bs4 import BeautifulSoup

#基本用法
url = "https://quotes.toscrape.com/"
try:
    resp = requests.get(url, timeout = 10,headers={"User-Agent": "Mozilla/5.0"})
    resp.raise_for_status()  # 確保請求成功
    soup = BeautifulSoup(resp.text, "html.parser")

#抓所有名言
# for quote in soup.select(".quote"):
#     text = quote.select_one(".text").get_text(strip=True)
#     author = quote.select_one(".author").get_text(strip=True)
#     print(f"{author} -> {text}" )

#只抓5筆
# for quote in soup.select(".quote")[:5]:
#     text = quote.select_one(".text").get_text(strip=True)
#     author = quote.select_one(".author").get_text(strip=True)
#     print(f"{author} → {text}")

#抓取並存檔
# quotes = []
# for q in soup.select(".quote")[:2]:
#     text = q.select_one(".text").get_text(strip=True)
#     author = q.select_one(".author").get_text(strip=True)
#     quotes.append(f"{author} - {text}")

# with open("quotes.txt", "a", encoding="utf-8") as f:
#     f.write("\n".join(quotes))

#練習
    lines = []
    for quote in soup.select(".quote")[:10]:
        text = quote.select_one(".text").get_text(strip=True)
        author = quote.select_one(".author").get_text(strip=True)
        line = f"{author} - {text}"
        print(line)
        lines.append(line)
    with open("quotes.txt", "w",encoding="utf-8") as f:
        f.write("\n".join(lines))
except requests.exceptions.RequestException as e:
    print(f"發生錯誤：{e}")