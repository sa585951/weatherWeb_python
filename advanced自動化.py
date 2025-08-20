import requests
import json
from datetime import datetime , timedelta
import schedule
import time
import os

# def fetch_single_api():
#     """先測試一個簡單的 API"""
#     url = "https://jsonplaceholder.typicode.com/posts/1"
    
#     try:
#         # 發送請求
#         response = requests.get(url, timeout=10)
#         print(f"狀態碼: {response.status_code}")
        
#         # 取得 JSON 資料
#         data = response.json()
#         print(f"取得資料: {data['title']}")
        
#         # 建立資料夾
#         folder = "data/posts"
#         if not os.path.exists(folder):
#             os.makedirs(folder)
#             print(f"建立資料夾: {folder}")
        
#         # 產生時間戳檔名
#         timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
#         filename = f"{folder}/post_{timestamp}.json"
        
#         # 儲存檔案
#         with open(filename, "w", encoding="utf-8") as f:
#             json.dump(data, f, indent=2, ensure_ascii=False)
        
#         print(f"儲存成功: {filename}")
#         return True
        
#     except Exception as e:
#         print(f"發生錯誤: {e}")
#         return False

# 執行測試
# if __name__ == "__main__":
#     fetch_single_api()

# 設定自動執行
# def run_scheduler():
#     schedule.every(10).seconds.do(fetch_single_api)

#     end_time = datetime.now() + timedelta(minutes=1)

#     print(f"開始執行,預計 {end_time.strftime('%H:%M:%S')} 結束")

#     while datetime.now() < end_time:
#         schedule.run_pending()
#         time.sleep(1)

#     print("執行完畢")

# if __name__ == "__main__":
#     run_scheduler()

# 多API 自動化
# apis = {
#     "posts": {
#         "url": "https://jsonplaceholder.typicode.com/posts/1",
#         "folder": "data/posts",
#         "fail_count": 0
#     },
#     "users": {
#         "url": "https://jsonplaceholder.typicode.com/users/1", 
#         "folder": "data/users",
#         "fail_count": 0
#     },
#     "todos": {
#         "url": "https://jsonplaceholder.typicode.com/todos/1",
#         "folder": "data/todos", 
#         "fail_count": 0
#     }
# }

# def fetch_api(api_name, api_config):
#     # 抓取指定 API 的資料
#     try:
#         response = requests.get(api_config["url"],timeout=10)
#         response.raise_for_status()  # 檢查狀態碼是否為 200
#         data = response.json()

#         #建立資料夾
#         folder = api_config["folder"]
#         if not os.path.exists(folder):
#             os.makedirs(folder)
#             print(f"建立資料夾: {folder}")

#         # 產生檔名
#         timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
#         filename = f"{folder}/{api_name}_{timestamp}.json"

#         # 儲存檔案
#         with open(filename, "w", encoding="utf-8") as f:
#             json.dump(data, f, indent=2, ensure_ascii=False)

#         print(f"成功儲存 {api_name} 資料到 {filename}")

#         # 成功時重置失敗計數
#         api_config["fail_count"] = 0
#         return True
    
#     except Exception as e:
#         print(f"抓取 {api_name} 失敗: {e}")
#         api_config["fail_count"] += 1
#         return False
    
# def run_all_apis():
#     #執行所有API
#     for api_name, api_config in apis.items():
#         #若失敗超過3次就跳過
#         if api_config["fail_count"] >= 3:
#             print(f"{api_name} 失敗次數過多，跳過抓取")
#             continue

#         fetch_api(api_name, api_config)

# def run_scheduler():
#     #設定每10秒執行所有API
#     schedule.every(10).seconds.do(run_all_apis)

#     #執行1.5分鐘
#     end_time = datetime.now() + timedelta(minutes=1.5)

#     print(f"開始執行,預計 {end_time.strftime('%H:%M:%S')} 結束")

#     while datetime.now() < end_time:
#         schedule.run_pending()
#         time.sleep(1)

#     print("執行完畢")
#     print("失敗統計:")
#     for api_name, api_config in apis.items():
#         print(f"{api_name} 失敗次數: {api_config['fail_count']}")

# #執行
# if __name__ == "__main__":
#     run_scheduler()

# 新的 API 設定（加上間隔時間和上次執行時間）
apis = {
    "posts": {
        "url": "https://jsonplaceholder.typicode.com/posts/1",
        "folder": "data/posts",
        "fail_count": 0,
        "interval": 10,  # 每 10 秒
        "last_run": None  # 記錄上次執行時間
    },
    "users": {
        "url": "https://jsonplaceholder.typicode.com/users/1", 
        "folder": "data/users",
        "fail_count": 0,
        "interval": 20,  # 每 20 秒
        "last_run": None
    },
    "todos": {
        "url": "https://jsonplaceholder.typicode.com/todos/1",
        "folder": "data/todos", 
        "fail_count": 0,
        "interval": 30,  # 每 30 秒
        "last_run": None
    }
}

def should_run_api(api_config):
    """判斷 API 是否該執行了"""
    # 如果從未執行過，當然要執行
    if api_config["last_run"] is None:
        return True
    
    # 如果失敗太多次，跳過
    if api_config["fail_count"] >= 3:
        return False
    
    # 計算距離上次執行多久了
    time_since_last = datetime.now() - api_config["last_run"]
    
    # 如果超過設定的間隔時間，就該執行了
    return time_since_last.total_seconds() >= api_config["interval"]

def fetch_api_data(api_name, api_config):
    """抓取 API 資料"""
    try:
        response = requests.get(api_config["url"], timeout=10)
        data = response.json()
        
        # 建立資料夾
        folder = api_config["folder"]
        if not os.path.exists(folder):
            os.makedirs(folder)
        
        # 產生檔名
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{folder}/{api_name}_{timestamp}.json"
        
        # 儲存檔案
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        
        print(f"[{datetime.now().strftime('%H:%M:%S')}] ✅ {api_name} 成功 (間隔:{api_config['interval']}秒)")
        
        # 成功後更新執行時間和重置失敗計數
        api_config["last_run"] = datetime.now()
        api_config["fail_count"] = 0
        return True
        
    except Exception as e:
        api_config["fail_count"] += 1
        print(f"[{datetime.now().strftime('%H:%M:%S')}] ❌ {api_name} 失敗 ({api_config['fail_count']} 次): {e}")
        return False

def run_flexible_scheduler():
    """彈性排程執行器"""
    end_time = datetime.now() + timedelta(minutes=2)  # 執行 2 分鐘
    
    print(f"開始執行不同頻率的 API 監控，預計 {end_time.strftime('%H:%M:%S')} 停止")
    print("posts: 每10秒, users: 每20秒, todos: 每30秒")
    
    while datetime.now() < end_time:
        # 檢查每個 API 是否該執行
        for api_name, api_config in apis.items():
            if should_run_api(api_config):
                fetch_api_data(api_name, api_config)
        
        # 每秒檢查一次
        time.sleep(1)
    
    print("\n執行完畢！")
    print("執行統計：")
    for api_name, api_config in apis.items():
        last_run_str = api_config["last_run"].strftime('%H:%M:%S') if api_config["last_run"] else "未執行"
        print(f"  {api_name}: 失敗 {api_config['fail_count']} 次, 最後執行: {last_run_str}")

# 執行
if __name__ == "__main__":
    run_flexible_scheduler()