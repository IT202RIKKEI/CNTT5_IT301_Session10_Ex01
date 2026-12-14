# Phân tích và thiết kế: soạn tin Zalo

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| **Chọn menu** | Lựa chọn chức năng (`str`, từ `"1"` đến `"6"`) | Thực thi chức năng tương ứng; chọn `"6"` in: `Đã lưu bản nháp. Tạm biệt!` và thoát | Nhập ngoài `"1"`–`"6"` (chữ cái, số âm, để trống): `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.` |
| **1. Xem tin nhắn** | Không có | `Tin nhắn: <nội dung các từ nối bởi dấu cách>` (hoặc `Tin nhắn: (trống)` nếu chưa có từ) | Không có ngoại lệ |
| **2. Gõ một từ** | Chuỗi văn bản (`str`, tự động cắt khoảng trắng 2 đầu) | `Tin nhắn: <nội dung mới>` (hàm trả về `str` từ vừa gõ) | Rỗng, toàn khoảng trắng, có dấu cách ở giữa, hoặc dài > 20 ký tự: `Lỗi: Mỗi lần gõ một từ, 1 đến 20 ký tự` |
| **3. Xóa từ cuối** | Không có | `Đã xóa "<từ>". Tin nhắn: <nội dung còn lại>` (hàm trả về `str` từ bị xóa) | Khi `words` đang rỗng: `Lỗi: Tin nhắn đang trống` |
| **4. Hoàn tác (Undo)** | Không có | `Đã hoàn tác (<gõ/xóa> "<từ>"). Tin nhắn: <nội dung>` (hàm trả về `tuple[str, str]`) | Khi `undo_stack` rỗng: `Lỗi: Không có thao tác để hoàn tác` |
| **5. Làm lại (Redo)** | Không có | `Đã làm lại (<gõ/xóa> "<từ>"). Tin nhắn: <nội dung>` (hàm trả về `tuple[str, str]`) | Khi `redo_stack` rỗng: `Lỗi: Không có thao tác để làm lại` |

---

## 2. Luồng chương trình

1. **Khởi tạo trạng thái (`Draft`):**
   * Tạo danh sách rỗng `words = []` lưu nội dung tin nhắn hiện tại.
   * Tạo hai ngăn xếp `undo_stack = ArrayStack()` (lưu lịch sử thao tác đã thực hiện) và `redo_stack = ArrayStack()` (lưu lịch sử thao tác vừa bị hoàn tác).
   * Trên CLI (`main.py`), nạp sẵn 3 từ mẫu `"Chào"`, `"anh"`, `"Hùng"` qua `type_word` để người dùng thao tác ngay.
2. **Vòng lặp menu điều khiển (`main.py`):**
   * Hiển thị menu 6 chức năng và đọc lựa chọn của người dùng qua `input().strip()`.
   * Bọc toàn bộ xử lý trong khối `try ... except ValueError as error:` để bắt mọi lỗi nghiệp vụ từ `soan_tin.py` và in theo đúng định dạng `Lỗi: <thông báo>` mà không làm sập chương trình.
3. **Luồng xử lý dữ liệu giữa `words` và hai ngăn xếp:**
   * **Gõ từ (`type_word`):** Kiểm tra hợp lệ (1–20 ký tự, không chứa khoảng trắng) $\rightarrow$ thêm vào cuối `words` $\rightarrow$ đẩy `("gõ", từ)` vào `undo_stack` $\rightarrow$ khởi tạo mới `redo_stack = ArrayStack()` để hủy nhánh làm lại cũ.
   * **Xóa từ (`delete_word`):** Kiểm tra `words` khác rỗng $\rightarrow$ rút từ cuối `words` $\rightarrow$ đẩy `("xóa", từ)` vào `undo_stack` $\rightarrow$ khởi tạo mới `redo_stack = ArrayStack()`.
   * **Hoàn tác (`undo`):** Rút `action = (loại, từ)` từ đỉnh `undo_stack` $\rightarrow$ thực hiện **ngược lại** trên `words` (nếu `"gõ"` thì `words.pop()`, nếu `"xóa"` thì `words.append(từ)`) $\rightarrow$ đẩy `action` sang `redo_stack`.
   * **Làm lại (`redo`):** Rút `action = (loại, từ)` từ đỉnh `redo_stack` $\rightarrow$ thực hiện **đúng lại** trên `words` (nếu `"gõ"` thì `words.append(từ)`, nếu `"xóa"` thì `words.pop()`) $\rightarrow$ đẩy `action` trở về `undo_stack`.

---

## 3. Hai ngăn xếp sau từng thao tác

Kịch bản chạy mẫu: khởi tạo sẵn `"Chào anh Hùng"` $\rightarrow$ xóa từ cuối $\rightarrow$ gõ `"Lan"` $\rightarrow$ hoàn tác 2 lần $\rightarrow$ làm lại 1 lần $\rightarrow$ gõ `"ơi"`.

| Thao tác | Tin nhắn (`words`) | Ngăn xếp hoàn tác (đáy $\rightarrow$ đỉnh) | Ngăn xếp làm lại (đáy $\rightarrow$ đỉnh) |
|---|---|---|---|
| Khởi tạo mẫu `"Chào anh Hùng"` | `Chào anh Hùng` | `[("gõ", "Chào"), ("gõ", "anh"), ("gõ", "Hùng")]` | `[]` |
| `delete_word()` *(Xóa từ cuối)* | `Chào anh` | `[("gõ", "Chào"), ("gõ", "anh"), ("gõ", "Hùng"), ("xóa", "Hùng")]` | `[]` |
| `type_word("Lan")` *(Gõ "Lan")* | `Chào anh Lan` | `[("gõ", "Chào"), ("gõ", "anh"), ("gõ", "Hùng"), ("xóa", "Hùng"), ("gõ", "Lan")]` | `[]` |
| `undo()` *(Hoàn tác lần 1)* | `Chào anh` | `[("gõ", "Chào"), ("gõ", "anh"), ("gõ", "Hùng"), ("xóa", "Hùng")]` | `[("gõ", "Lan")]` |
| `undo()` *(Hoàn tác lần 2)* | `Chào anh Hùng` | `[("gõ", "Chào"), ("gõ", "anh"), ("gõ", "Hùng")]` | `[("gõ", "Lan"), ("xóa", "Hùng")]` |
| `redo()` *(Làm lại lần 1)* | `Chào anh` | `[("gõ", "Chào"), ("gõ", "anh"), ("gõ", "Hùng"), ("xóa", "Hùng")]` | `[("gõ", "Lan")]` |
| `type_word("ơi")` *(Gõ từ mới)* | `Chào anh ơi` | `[("gõ", "Chào"), ("gõ", "anh"), ("gõ", "Hùng"), ("xóa", "Hùng"), ("gõ", "ơi")]` | `[]` *(bị xóa sạch)* |

---

## 4. Đỉnh ở cuối hay ở đầu list

* **Vị trí đỉnh ngăn xếp:** Trong `ArrayStack`, đỉnh ngăn xếp bắt buộc đặt ở **cuối `list` (`index = -1`)**, còn đáy ngăn xếp nằm ở đầu `list` (`index = 0`).
* **Các thao tác tương ứng:**
  * `push(value)` dùng `self._items.append(value)` (thêm vào cuối).
  * `pop()` dùng `self._items.pop()` (lấy và xóa ở cuối).
  * `peek()` dùng `self._items[-1]` (đọc phần tử cuối).
* **Phân tích hiệu năng (Big-O):**
  * Vì `list` trong Python là mảng động lưu các tham chiếu liên tiếp trong bộ nhớ, thao tác `append()` và `pop()` ở cuối mảng không làm thay đổi vị trí các phần tử đứng trước (**0 tham chiếu bị dịch chuyển**), đạt độ phức tạp **$O(1)$**.
  * Ngược lại, nếu đặt đỉnh ở đầu `list` (`insert(0, value)` và `pop(0)`), mỗi lần thêm/xóa phải dịch chuyển toàn bộ $n$ tham chiếu còn lại sang phải hoặc trái, làm độ phức tạp suy biến thành **$O(n)$** cho mỗi thao tác.