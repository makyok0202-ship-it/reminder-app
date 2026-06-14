def add_reminder(reminders, text):
    reminders.append(text)
    print(f"追加しました: {text}")


def list_reminders(reminders):
    if not reminders:
        print("リマインダーはありません。")
        return
    for i, reminder in enumerate(reminders, 1):
        print(f"{i}. {reminder}")


def delete_reminder(reminders, index):
    if index < 1 or index > len(reminders):
        print("無効な番号です。")
        return
    removed = reminders.pop(index - 1)
    print(f"削除しました: {removed}")


def main():
    reminders = []
    print("リマインダーアプリへようこそ！")

    while True:
        print("\n1: 追加  2: 一覧  3: 削除  4: 終了")
        choice = input("選択: ").strip()

        if choice == "1":
            text = input("リマインダー内容: ").strip()
            if text:
                add_reminder(reminders, text)
        elif choice == "2":
            list_reminders(reminders)
        elif choice == "3":
            list_reminders(reminders)
            try:
                index = int(input("削除する番号: "))
                delete_reminder(reminders, index)
            except ValueError:
                print("数字を入力してください。")
        elif choice == "4":
            print("終了します。")
            break
        else:
            print("1〜4で選択してください。")


if __name__ == "__main__":
    main()
