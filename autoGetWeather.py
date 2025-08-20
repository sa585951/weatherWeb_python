import requests
import json
from datetime import datetime,timedelta
import os
import time
import urllib3

# 暫時禁用 SSL 警告
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

Weather_API_Key = "CWA-104A43E2-D363-4E7E-A1FC-4EA20B332964"
BASE_URL = "https://opendata.cwa.gov.tw/api/v1/rest/datastore"

weather_apis = {
    "taipei":{
        "url": f"{BASE_URL}/F-C0032-001",
        "params":{
            "Authorization":Weather_API_Key,
            "locationName":"臺北市"
        },
        "folder":"data/weather/taipei",
        "interval": 5,# 5分鐘
        "last_run": None,  # 記錄上次執行時間
        "fail_count": 0  # 失敗次數
    },
    "newtaipei":{
        "url": f"{BASE_URL}/F-C0032-001",
        "params":{
            "Authorization":Weather_API_Key,
            "locationName":"新北市"
        },
        "folder":"data/weather/newtaipei",
        "interval": 5,  # 5分鐘
        "last_run": None,
        "fail_count": 0
    },
    "tainan":{
        "url": f"{BASE_URL}/F-C0032-001",
        "params":{
            "Authorization":Weather_API_Key,
            "locationName":"臺南市"
        },
        "folder":"data/weather/tainan",
        "interval": 5,  # 5分鐘
        "last_run": None,
        "fail_count": 0
    }
}

def should_run_api(api_config):
    if api_config["last_run"] is None:
        return True
    
    if api_config["fail_count"] >= 3:
        print(f"❗ {api_config['folder']} 連續失敗超過3次，暫停執行。")
        return False
    
    time_since_last_run = datetime.now() - api_config["last_run"]
    interval_seconds = api_config["interval"] * 60  # 轉換為秒

    return time_since_last_run.total_seconds() >= interval_seconds

def fetch_wather_data(city_name,api_config):
    """抓取之定程式的天氣資料"""
    try:
        response = requests.get(
            api_config["url"],
            params = api_config["params"],
            timeout=15,
            verify=False  # 忽略 SSL 驗證
            )
        
        print(f"[{datetime.now().strftime('%H:%M:%S')}] {city_name} API 狀態碼: {response.status_code}")

        if response.status_code == 200:
            data = response.json()

            # 建立資料夾
            folder = api_config["folder"]
            if not os.path.exists(folder):
                os.makedirs(folder)

            # 產生檔名
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"{folder}/{city_name}_{timestamp}.json"

            with open(filename, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            
            #嘗試解析重要資料
            try:
                records = data.get("records", {})
                location = records.get("location", [])
                if location:
                    city_data = location[0]
                    city_name_api = city_data.get("locationName", "未知")

                    #嘗試取得溫度資訊
                    weather_elements = city_data.get("weatherElement", [])
                    temp_info = "溫度資訊解析中..."
                    for element in weather_elements:
                        if element.get("elementName") == "MaxT":
                            time_data = element.get("time", [])
                            if time_data:
                                temp_value = time_data[0].get("parameter",{}).get("parameterName","N/A")
                                temp_info = f"最高溫度: {temp_value}°C"
                                break



                    print(f"✅ [{datetime.now().strftime('%H:%M:%S')}] {city_name} ({city_name_api}) - {temp_info}")
                else:
                    print(f"✅ {city_name} 原始資料已儲存: {filename}")
            except :
                print(f"✅ {city_name} 原始資料已儲存: {filename}")

            
            # 成功後更新
            api_config["last_run"] = datetime.now()
            api_config["fail_count"] = 0
            return True
        else:
            print(f"❌ {city_name} API 錯誤: {response.status_code}")
            print(f"錯誤內容: {response.text[:200]}")
            api_config["fail_count"] += 1
            return False
    except Exception as e:
        api_config["fail_count"] += 1
        print(f"❌ {city_name} API 請求失敗: {e}")
        return False
    
# def test_single_city():
#     """測試單一城市的天氣資料抓取"""
#     print("=== 測試台北市天氣 API ===")
    
#     result = fetch_wather_data("taipei", weather_apis["taipei"])
#     if result:
#         print("測試成功！可以開始多城市監控了。")
#     else:
#         print("測試失敗，請檢查 API key 或網路連線。")

def run_weather_monitoring():
    """執行天氣監控"""
    end_time = datetime.now() + timedelta(minutes = 12)  # 監控12分鐘

    print("🌤️  台灣天氣監控系統啟動")
    print(f"監控城市: {', '.join(weather_apis.keys())}")
    print(f"執行頻率: 台北{weather_apis['taipei']['interval']}分鐘, "
          f"新北{weather_apis['newtaipei']['interval']}分鐘, "
          f"台南{weather_apis['tainan']['interval']}分鐘")
    print(f"預計 {end_time.strftime('%H:%M:%S')} 停止")
    print("=" * 50)

    while datetime.now() < end_time:
        for city_name, api_config in weather_apis.items():
            if should_run_api(api_config):
                if api_config["fail_count"] >= 3:
                    print(f"⏭️  [{datetime.now().strftime('%H:%M:%S')}] 跳過 {city_name} (失敗次數過多)")
                else:
                    fetch_wather_data(city_name, api_config)

        time.sleep(30)  # 每10秒檢查一次

    print("\n" + "=" * 50)
    print("🏁 監控完成！統計結果：")
    for city_name, api_config in weather_apis.items():
        last_run_str = api_config["last_run"].strftime('%H:%M:%S') if api_config["last_run"] else "未執行"
        status = "正常" if api_config["fail_count"] < 3 else "已停用"
        print(f"📊 {city_name}: 失敗 {api_config['fail_count']} 次, 最後執行: {last_run_str}, 狀態: {status}")


if __name__ == "__main__":
    run_weather_monitoring()
    
