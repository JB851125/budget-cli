from utils import load_records, add_record, list_records, delete_record


def main():
    print("=== 歡迎使用 CLI 記帳程式 ===")
    records = load_records()

    while True:
        print("\n請選擇功能:")
        print("1. 新增記錄")
        print("2. 列出所有記錄")
        print("3. 刪除記錄")
        print("0. 離開")

        choice = input("輸入選項: ")

        if choice == "1":
            date = input("日期 (YYYY-MM-DD): ")
            type_ = input("類型 (expense / income): ")  # 支出. / 收入.
            category = input("分類: ")
            amount = input("金額: ")
            note = input("備註: ")
            add_record(records, date, type_, category, amount, note)

        elif choice == "2":
            list_records(records)

        elif choice == "3":
            record_id = input("請輸入要刪除的記錄 ID:")
            records = delete_record(records, record_id)

        elif choice == "0":
            print("感謝使用，再見!")
            break

        else:
            print("⚠️ 請輸入正確選項！")


if __name__ == "__main__":
    main()
