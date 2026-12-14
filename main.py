"""Chương trình menu dòng lệnh soạn tin nhắn Zalo. Chạy: python main.py"""
from soan_tin import Draft, type_word, delete_word, undo, redo


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== ZALO - SOẠN TIN NHẮN =====")
    print("1. Xem tin nhắn")
    print("2. Gõ một từ")
    print("3. Xóa từ cuối")
    print("4. Hoàn tác")
    print("5. Làm lại")
    print("6. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-6; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    draft = Draft()
    for word in ("Chào", "anh", "Hùng"):
        type_word(draft, word)

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-6): ").strip()

        try:
            match choice:
                case "1":
                    print(f"Tin nhắn: {draft.text()}")
                case "2":
                    text = input("Nhập từ: ")
                    type_word(draft, text)
                    print(f"Tin nhắn: {draft.text()}")
                case "3":
                    removed = delete_word(draft)
                    print(f'Đã xóa "{removed}". Tin nhắn: {draft.text()}')
                case "4":
                    action_type, word = undo(draft)
                    print(
                        f'Đã hoàn tác ({action_type} "{word}"). Tin nhắn: {draft.text()}')
                case "5":
                    action_type, word = redo(draft)
                    print(
                        f'Đã làm lại ({action_type} "{word}"). Tin nhắn: {draft.text()}')
                case "6":
                    print("Đã lưu bản nháp. Tạm biệt!")
                    break
                case _:
                    print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")
        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()
