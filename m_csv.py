import csv
import json
import pandas as pd
import requests

# data = [
#     {"id": 1, "name": "Alice", "score": 90},
#     {"id": 2, "name": "Bob", "score": 85},
# ]
#寫入csv
# with open("students.csv", "w", newline="", encoding="utf-8") as f:
#     writer = csv.DictWriter(f, fieldnames=["id", "name", "score"])
#     writer.writeheader()
#     for row in data:
#         writer.writerow(row)
#讀取csv
# with open("students.csv", "r", encoding="utf-8") as f:
#     reader = csv.DictReader(f)
#     for row in reader:
#         print(row["name"], row["score"])

#Json進階操作
#Python -> Json
# data = {"name": "Charlie","skills":["Python","QA"]}
# with open("data.json","w",encoding="utf-8") as f:
#     json.dump(data, f, ensure_ascii=False, indent=2)

#Json -> Python
# with open("data.json","r", encoding = "utf-8") as f:
#     obj = json.load(f)
#     print(obj["skills"])

#Pandas讀取csv
# df = pd.read_csv("students.csv")
# print(df)
# print(df.describe())

#篩選&排序
# high_score = df[df["score"] >= 90]
# print(high_score)

#排序
# df_sorted = df.sort_values(by="score", ascending=False)
# print(df_sorted)

#存檔
# df_sorted.to_csv("sorted_students.csv", index=False, encoding="utf-8")

# Step 1: 抓取 API JSON
url = "https://jsonplaceholder.typicode.com/users"
resp = requests.get(url, timeout=10)
resp.raise_for_status()
users = resp.json()

# Step 2: 存成 CSV
# csv_file = "users.csv"
# with open(csv_file, "w", newline="", encoding="utf-8") as f:
#     writer = csv.DictWriter(f, fieldnames=["id", "name", "email", "website"])
#     writer.writeheader()
#     for u in users:
#         writer.writerow({
#             "id": u["id"],
#             "name": u["name"],           
#             "email": u["email"],
#             "website": u["website"]
#         })

# print(f"已將 {len(users)} 筆資料存成 {csv_file}")

# Step 3: 用 pandas 讀取 CSV
# df = pd.read_csv(csv_file)

# Step 4: 找出名字最長的 3 個人
# df["name_length"] = df["name"].apply(len)
# top3 = df.sort_values(by="name_length", ascending=False).head(3)

# Step 5: 輸出成 CSV
# top3_file = "top3_users.csv"
# top3.to_csv(top3_file, index=False, encoding="utf-8")

# print(f"已將名字最長的 3 個人輸出到 {top3_file}")

#延伸
# rows = []
# for u in users:
#     rows.append({
#         "id": u["id"],
#         "name": u["name"],
#         "email": u["email"],
#         "website": u["website"],
#         "city":u.get("address", {}).get("city", ""),
#         "company": u.get("company", {}).get("name", "")
#     })

# with open("users_extended.csv", "w", newline="", encoding="utf-8") as f:
#     w = csv.DictWriter(f, fieldnames=["id", "name", "email", "website", "city", "company"])
#     w.writeheader()
#     w.writerows(rows)

# print("OK -> users_extended.csv")

# df = pd.read_csv("users_extended.csv")

#延伸欄位
# df["name_length"] = df["name"].apply(len)
# df["email_domain"] = df["email"].str.split("@").str[-1]

# top3 = df.sort_values(by="name_length", ascending=False).head(3)
# top3.to_csv("top3_users_extended.csv", index=False, encoding="utf-8")

# filtered = df[df["city"].str.contains("K", case=False, na=False)]
# filtered.to_csv("users_in_city_k.csv", index=False, encoding="utf-8")

# domain_contains = df.groupby("email_domain", dropna=False)["id"].count().reset_index(name="count")\
#                     .sort_values(by="count", ascending=False)
# domain_contains.to_csv("email_domain_counts.csv", index=False, encoding="utf-8")

#延伸練習
rows = []
for u in users:
    rows.append({
        "id": u["id"],
        "name": u["name"],
        "email": u["email"],
        "website": u["website"],
        "lat":u.get("address", {}).get("geo", {}).get("lat", ""),
        "lng": u.get("address", {}).get("geo", {}).get("lng", ""),
        "company": u.get("company",{}).get("name", "")
    })

with open("address_company.csv","w", newline = "" ,encoding= "utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["id", "name", "email", "website", "lat", "lng", "company"])
    w.writeheader()
    w.writerows(rows)

df = pd.read_csv("address_company.csv")

company_counts = df.groupby("company", dropna=False)["id"].count().reset_index(name="count")\
                    .sort_values(by="count", ascending=False)
company_counts_ge2 = company_counts[company_counts["count"] >= 2]

company_counts_ge2.to_csv("company_counts_ge2.csv", index=False, encoding="utf-8")