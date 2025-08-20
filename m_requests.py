import requests

#request 基本結構
# url = "https://jsonplaceholder.typicode.com/posts/1"
# response = requests.get(url)
# response.raise_for_status()  # Raise an error for bad responses
# data = response.json()
# print(data["id"],data["title"])

#傳遞查詢參數
# url = "https://jsonplaceholder.typicode.com/posts"
# params = {"userId": 1}
# resp =requests.get(url, params=params)
# posts = resp.json()

# for p in posts:
#     print(f"{p['id']} -> {p['title']}")  # Print post ID and title

#下載檔案
url = "https://via.placeholder.com/150"

try:
    resp = requests.get(url, timeout=10)
    resp.raise_for_status()
    with open("image.png", "wb") as f:
        f.write(resp.content)
    print("下載完成")

except requests.exceptions.ConnectionError:
    print("無法連線到網站，請檢查網路或更換網址")
except Exception as e:
    print(f"發生錯誤：{e}")