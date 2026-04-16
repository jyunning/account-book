import json
from datetime import datetime
from pathlib import Path


DATA_FILE = Path("records.json")


def load_records():
    if not DATA_FILE.exists():
        return []

    try:
        return json.loads(DATA_FILE.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        print("資料檔損壞，已改用空白資料重新開始。")
        return []


def save_records(records):
    DATA_FILE.write_text(
        json.dumps(records, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )


def input_amount():
    while True:
        raw = input("金額: ").strip()
        try:
            amount = float(raw)
            if amount <= 0:
                print("請輸入大於 0 的金額。")
                continue
            return amount
        except ValueError:
            print("請輸入有效的數字。")


def input_type():
    while True:
        record_type = input("類型 (1=收入, 2=支出): ").strip()
        if record_type == "1":
            return "收入"
        if record_type == "2":
            return "支出"
        print("請輸入 1 或 2。")


def add_record(records):
    print("\n新增記帳")
    record_type = input_type()
    category = input("分類: ").strip() or "未分類"
    note = input("備註: ").strip()
    amount = input_amount()

    records.append(
        {
            "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "type": record_type,
            "category": category,
            "note": note,
            "amount": amount,
        }
    )
    save_records(records)
    print("已儲存。\n")


def show_records(records):
    print("\n記帳明細")
    if not records:
        print("目前沒有任何記錄。\n")
        return

    for index, record in enumerate(records, start=1):
        note = f" / {record['note']}" if record["note"] else ""
        print(
            f"{index}. [{record['time']}] {record['type']} "
            f"{record['amount']:.0f} 元 - {record['category']}{note}"
        )
    print()


def show_summary(records):
    income = sum(record["amount"] for record in records if record["type"] == "收入")
    expense = sum(record["amount"] for record in records if record["type"] == "支出")
    balance = income - expense

    print("\n收支摘要")
    print(f"總收入: {income:.0f} 元")
    print(f"總支出: {expense:.0f} 元")
    print(f"目前結餘: {balance:.0f} 元\n")


def main():
    records = load_records()

    while True:
        print("=== 簡易記帳程式 ===")
        print("1. 新增記錄")
        print("2. 查看明細")
        print("3. 查看摘要")
        print("4. 離開")

        choice = input("請選擇功能: ").strip()
        print()

        if choice == "1":
            add_record(records)
        elif choice == "2":
            show_records(records)
        elif choice == "3":
            show_summary(records)
        elif choice == "4":
            print("謝謝使用，再見。")
            break
        else:
            print("無效選項，請重新輸入。\n")


if __name__ == "__main__":
    main()
