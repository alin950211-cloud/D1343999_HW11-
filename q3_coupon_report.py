# HW11 曾雅琳
# 學號：D1343999

student_id = input("請輸入完整學號：").strip().upper()
tail = student_id[-3:]
S = int(tail)
# HW11 第三題
student_id = input("請輸入完整學號：").strip().upper()
tail = student_id[-3:]
S = int(tail)

# 測試一的原始資料：依固定公式建立；測試二只調整題目測試表指定的項目。
records = [
    {"id": f"{student_id}-R1", "visits": 40+S, "raw_orders": str(4+S%3)},
    {"id": f"{student_id}-R2", "visits": 20+S, "raw_orders": "0"},
    {"id": f"{student_id}-R3", "visits": 30+S, "raw_orders": ""},
    {"id": f"{student_id}-R4", "visits": 10+S, "raw_orders": None},
    {"id": f"{student_id}-R5", "visits": 10+S, "raw_orders": "-1"},
    {"id": f"{student_id}-R6", "visits": 2,    "raw_orders": "3"},
    {"id": f"{student_id}-R7", "visits": 0,    "raw_orders": "0"},
    {"id": f"{student_id}-R8", "visits": 10+S, "raw_orders": "2.5"},
    {"id": f"{student_id}-R9", "visits": 10+S, "raw_orders": str(2+S%2)},
]
for record in records:
    print(record)


print("學號", student_id, "測試一", "R6設定", records[5])

counts = {"有效": 0, "缺漏": 0, "格式錯誤": 0, "範圍錯誤": 0}
total_visits = 0
total_orders = 0

for record in records:
    visits = record["visits"]
    raw_orders = record["raw_orders"]
    orders = None
    rate = None

    if raw_orders is None:
        status = "缺漏"
    else:
        try:
            orders = int(raw_orders)
        except ValueError:
            status = "格式錯誤"
        else:
            if orders < 0 or orders > visits:
                status = "範圍錯誤"
            else:
                status = "有效"
                total_visits += visits
                total_orders += orders

                if visits > 0:
                    rate = orders / visits

    counts[status] += 1

    if status == "有效":
        print(record["id"], status, "兌換次數:", orders, "轉換率:", rate)
    else:
        print(record["id"], status)

if total_visits > 0:
    total_rate = total_orders / total_visits
else:
    total_rate = None

print("四類筆數:", counts)
print("分類總筆數:", sum(counts.values()))
print("有效總到站人次:", total_visits)
print("有效總兌換次數:", total_orders)
print("加總轉換率:", total_rate)

records[5]["visits"] = 3
print("學號", student_id, "測試二", "R6設定", records[5])

counts = {"有效": 0, "缺漏": 0, "格式錯誤": 0, "範圍錯誤": 0}
total_visits = 0
total_orders = 0

for record in records:
    visits = record["visits"]
    raw_orders = record["raw_orders"]
    orders = None
    rate = None

    if raw_orders is None:
        status = "缺漏"
    else:
        try:
            orders = int(raw_orders)
        except ValueError:
            status = "格式錯誤"
        else:
            if orders < 0 or orders > visits:
                status = "範圍錯誤"
            else:
                status = "有效"
                total_visits += visits
                total_orders += orders

                if visits > 0:
                    rate = orders / visits

    counts[status] += 1

    if status == "有效":
        print(record["id"], status, "兌換次數:", orders, "轉換率:", rate)
    else:
        print(record["id"], status)

if total_visits > 0:
    total_rate = total_orders / total_visits
else:
    total_rate = None

print("四類筆數:", counts)
print("分類總筆數:", sum(counts.values()))
print("有效總到站人次:", total_visits)
print("有效總兌換次數:", total_orders)
print("加總轉換率:", total_rate)
