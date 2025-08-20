import os
from datetime import datetime, timedelta
import requests
import schedule
import time

# 批次重新命名檔案
# folder = "D:/Project/test/testfile"
# prefix = "OMG"
# prefix2 = "NONONO"
# target_ext = ".txt"
# today_str = datetime.now().strftime("%Y%m%d")

# for i, filename in enumerate(os.listdir(folder), start=1):
#     old_path = os.path.join(folder, filename)
#     if os.path.isfile(old_path):
#         ext = os.path.splitext(filename)[1]  # 取副檔名
#         if ext in target_ext:
#             new_name = f"{prefix}_{today_str}{i}{ext}"   # 001, 002, 003
#         else:
#             new_name = f"{prefix2}_{i:03}_other{ext}"
#         new_path = os.path.join(folder, new_name)
#         os.rename(old_path, new_path)
#         print(f"{filename} -> {new_name}")

# print("批次重新命名完成！")

#自動API呼叫

# url = "https://jsonplaceholder.typicode.com/posts"
# resp = requests.get(url, timeout = 10)
# resp.raise_for_status()  # 確認請求成功

# today = datetime.now().strftime("%Y%m%d")  # 取得今天日期
# filename = f"posts_{today}.json"

# with open(filename, "w", encoding="utf-8") as f:
#     f.write(resp.text)

# print(f"API資料已儲存至 {filename}")

# 簡單定時任務

# folder = "testdata"
# os.makedirs(folder, exist_ok=True)  # 確保資料夾存在

# def job():
#     url = "https://jsonplaceholder.typicode.com/posts"
#     resp = requests.get(url, timeout = 10)
#     resp.raise_for_status()  # 確認請求成功
#     today = datetime.now().strftime("%Y%m%d_%H%M%S")  # 取得今天日期

#     filename = os.path.join(folder,f"posts_{today}.json")
#     with open(filename, "w", encoding="utf-8") as f:
#         f.write(resp.text)

#     print(f"API資料已儲存至 {filename}")

# schedule.every(10).seconds.do(job) #每10秒執行一次

# end_time = datetime.now() + timedelta(seconds = 31)
# while datetime.now() <= end_time:
#     schedule.run_pending()  # 執行所有排定的任務
#     time.sleep(1)  # 暫停1秒，避免CPU過度使用

