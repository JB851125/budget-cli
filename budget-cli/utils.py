import json
import uuid
from pathlib import Path

DATA_FILE = Path("data/records.json")


def load_records():
    """讀取 JSON 檔案資料，如果檔案不存在或格式錯誤，回傳列表"""
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("⚠️ 檔案格式錯誤，已重置資料")
        return []


def save_records(records):
    """將資料寫入 JSON 檔案"""
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(records, f, ensure_ascii=False, indent=2)


def save_records(records):
    """將資料寫入 JSON 檔案"""
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(records, f, ensure_ascii=False, indent=2)


def generate_id(records):
    """產出 6 碼短 ID ， 並確保不重複"""
    while True:
        record_id = str(uuid.uuid4())[:6]
        if all(r["id"] != record_id for r in records):
            return record_id


def add_record(records, date, type_, category, amount, note):
    """新增一筆記帳紀錄"""
    record = {
        "id": generate_id(records),
        "date": date,
        "type": type_,
        "category": category,
        "amount": float(amount),
        "note": note,
    }
    records.append(record)
    save_records(records)
    print(f"✅ 已新增記錄：{record['id']}")


def list_records(records):
    """列出所有記帳紀錄"""
    if not records:
        print("目前沒有任何記錄。")
        return
    for r in records:
        print(
            f"{r['date']} | {r['type']} | {r['category']} | ${r['amount']} | {r['note']} | ID: {r['id']}"
        )


def delete_record(records, record_id):
    """刪除指定 ID 的紀錄"""
    new_records = [r for r in records if r["id"] != record_id]
    if len(new_records) == len(records):
        print(f"⚠️ 找不到 ID: {record_id}")
    else:
        save_records(new_records)
        print(f"✅ 已刪除紀錄 ID: {record_id}")
    return new_records
