from flask import Flask, jsonify, render_template_string
import json
import os
from datetime import datetime

app = Flask(__name__)

# 修改 HTML 模板，加上溫度顯示
HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>台灣天氣監控系統</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 40px; background-color: #f0f8ff; }
        .weather-card { 
            background: white; 
            padding: 20px; 
            margin: 10px; 
            border-radius: 10px; 
            box-shadow: 0 2px 5px rgba(0,0,0,0.1);
        }
        .city-name { color: #2c5282; font-size: 24px; margin-bottom: 10px; }
        .temperature { color: #e53e3e; font-size: 32px; font-weight: bold; margin: 15px 0; }
        .update-time { color: #666; font-size: 14px; }
        .error { color: red; }
        .weather-info { color: #4a5568; margin: 10px 0; }
        .auto-refresh { 
            background: #e2e8f0; 
            padding: 10px; 
            border-radius: 5px; 
            margin-bottom: 20px; 
            text-align: center;
        }
        .countdown { color: #2c5282; font-weight: bold; }
    </style>
</head>
<body>
    <div class="auto-refresh">
        🔄 頁面會自動重新整理 | 下次更新倒數：<span class="countdown" id="countdown">30</span> 秒
    </div>
    
    <h1>🌤️ 台灣天氣監控系統</h1>
    <p>即時顯示台北、新北、台南的天氣資料</p>
    
    {% for city_data in weather_data %}
    <div class="weather-card">
        {% if city_data.error %}
            <div class="city-name">{{ city_data.city }}</div>
            <div class="error">{{ city_data.error }}</div>
        {% else %}
            <div class="city-name">{{ city_data.city_name }}</div>
            
            {% if city_data.max_temperature %}
                <div class="temperature">🌡️ {{ city_data.max_temperature }}°C</div>
            {% else %}
                <div class="temperature">🌡️ 溫度資料解析中...</div>
            {% endif %}
            
            {% if city_data.weather_description %}
                <div class="weather-info">☁️ {{ city_data.weather_description }}</div>
            {% endif %}
            
            <p><strong>📅 資料時間：</strong>{{ city_data.update_time }}</p>
            <p><strong>📁 檔案：</strong>{{ city_data.filename }}</p>
            <p><strong>✅ 狀態：</strong>{{ city_data.status }}</p>
        {% endif %}
    </div>
    {% endfor %}
    
    <div style="margin-top: 30px;">
        <h3>🔗 API 端點：</h3>
        <ul>
            <li><a href="/api/weather/taipei">/api/weather/taipei</a> - 台北 JSON 資料</li>
            <li><a href="/api/weather/newtaipei">/api/weather/newtaipei</a> - 新北 JSON 資料</li>
            <li><a href="/api/weather/tainan">/api/weather/tainan</a> - 台南 JSON 資料</li>
        </ul>
    </div>
    
    <script>
        // 自動重新整理倒數
        let countDown = 30; // 30 秒後重新整理
        const countdownElement = document.getElementById('countdown');
        
        function updateCountdown() {
            countdownElement.textContent = countDown;
            countDown--;
            
            if (countDown < 0) {
                // 重新整理頁面
                location.reload();
            }
        }
        
        // 每秒更新倒數
        setInterval(updateCountdown, 1000);
        
        console.log('🔄 自動重新整理已啟動，每 30 秒更新一次');
    </script>
</body>
</html>
"""

def get_latest_weather_file(city):
    """取得最新的天氣檔案"""
    folder_path = f"data/weather/{city}"
    
    if not os.path.exists(folder_path):
        return None
        
    files = [f for f in os.listdir(folder_path) if f.endswith('.json')]
    if not files:
        return None
        
    files.sort(reverse=True)
    return os.path.join(folder_path, files[0])

def parse_weather_data(data):
    """解析天氣資料，提取最高溫度"""
    max_temp = None
    weather_desc = None
    
    try:
        records = data.get("records", {})
        locations = records.get("location", [])
        
        if locations:
            location = locations[0]
            weather_elements = location.get("weatherElement", [])
            
            # 尋找最高溫度（MaxT）
            for element in weather_elements:
                element_name = element.get("elementName")
                
                if element_name == "MaxT":  # 最高溫度
                    time_data = element.get("time", [])
                    if time_data:
                        parameter = time_data[0].get("parameter", {})
                        max_temp = parameter.get("parameterName", "N/A")
                
                elif element_name == "Wx":  # 天氣現象
                    time_data = element.get("time", [])
                    if time_data:
                        parameter = time_data[0].get("parameter", {})
                        weather_desc = parameter.get("parameterName", "N/A")
                        
    except Exception as e:
        print(f"解析天氣資料時發生錯誤: {e}")
    
    return max_temp, weather_desc

@app.route("/")
def home():
    """首頁 - 顯示所有城市的天氣與溫度"""
    cities = ["taipei", "newtaipei", "tainan"]
    weather_data = []
    
    for city in cities:
        latest_file = get_latest_weather_file(city)
        
        if latest_file:
            try:
                with open(latest_file, "r", encoding="utf-8") as f:
                    data = json.load(f)
                
                # 解析城市名稱
                city_name = "未知城市"
                if "records" in data and "location" in data["records"]:
                    locations = data["records"]["location"]
                    if locations:
                        city_name = locations[0].get("locationName", "未知城市")
                
                # 解析溫度資料
                max_temp, weather_desc = parse_weather_data(data)
                
                # 取得檔案修改時間
                file_time = datetime.fromtimestamp(os.path.getmtime(latest_file))
                
                weather_data.append({
                    "city": city,
                    "city_name": city_name,
                    "max_temperature": max_temp,
                    "weather_description": weather_desc,
                    "filename": os.path.basename(latest_file),
                    "update_time": file_time.strftime("%Y-%m-%d %H:%M:%S"),
                    "status": "資料正常",
                    "error": None
                })
                
            except Exception as e:
                weather_data.append({
                    "city": city,
                    "error": f"讀取檔案錯誤: {str(e)}"
                })
        else:
            weather_data.append({
                "city": city,
                "error": "找不到天氣資料檔案"
            })
    
    return render_template_string(HTML_TEMPLATE, weather_data=weather_data)

@app.route("/api/weather/<city>")
def get_weather_api(city):
    """API 端點 - 回傳指定城市的 JSON 資料"""
    latest_file = get_latest_weather_file(city)
    
    if not latest_file:
        return jsonify({"error": f"找不到 {city} 的天氣資料"}), 404
    
    try:
        with open(latest_file, "r", encoding="utf-8") as f:
            data = json.load(f)
        return jsonify(data)
    except Exception as e:
        return jsonify({"error": f"讀取資料錯誤: {str(e)}"}), 500

@app.route("/api/weather/<city>/simple")
def get_simple_weather(city):
    """簡化的 API - 只回傳重要資訊"""
    latest_file = get_latest_weather_file(city)
    
    if not latest_file:
        return jsonify({"error": f"找不到 {city} 的天氣資料"}), 404
    
    try:
        with open(latest_file, "r", encoding="utf-8") as f:
            data = json.load(f)
        
        city_name = "未知城市"
        if "records" in data and "location" in data["records"]:
            locations = data["records"]["location"]
            if locations:
                city_name = locations[0].get("locationName", "未知城市")
        
        max_temp, weather_desc = parse_weather_data(data)
        
        return jsonify({
            "city": city_name,
            "max_temperature": max_temp,
            "weather_description": weather_desc,
            "update_time": datetime.fromtimestamp(os.path.getmtime(latest_file)).isoformat()
        })
        
    except Exception as e:
        return jsonify({"error": f"讀取資料錯誤: {str(e)}"}), 500

if __name__ == "__main__":
    print("🌐 Flask 天氣網站啟動中...")
    print("📱 請打開瀏覽器訪問: http://127.0.0.1:5000")
    print("🌡️  現在會顯示最高溫度了！")
    app.run(debug=True, port=5000)